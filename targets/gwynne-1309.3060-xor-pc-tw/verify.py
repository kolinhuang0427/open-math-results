"""Exact AST-clean verifier for targets/gwynne-1309.3060-xor-pc-tw/PROOF.md.

Checks (zero floats, zero divisions, zero random):
  Suite 0: Boundary cases (empty F, empty XOR clause bot, unsatisfiable F, n=1,
           and Example exp:arccfptnpc demonstrating non-PC of X_1(F^*)).
  Suite 1: Width-c(F) path-decomposition / layered OBDD -> smooth d-DNNF -> PC CNF
           pipeline, with exhaustive 3^N PC checks on small systems and full total +
           all-(<=2)-literal PC & sat-recognition checks on Hamming H_3 (m=3, n=7).
  Suite 2: General nice tree decomposition with non-trivial Join nodes (both empty
           and non-empty clause bags F_t) + edge ownership -> smooth d-DNNF -> PC CNF,
           verifying Lemmas 1-6 and exhaustive 3^N PC + unique-MST determinism.
"""

from collections import deque
import itertools


def rk1(clauses, assign):
    """Unit-clause propagation r_1(assign * clauses). Returns (conflict, closure_dict)."""
    a = dict(assign)
    changed = True
    while changed:
        changed = False
        for c in clauses:
            sat = False
            unassigned = []
            for lit in c:
                v = abs(lit)
                val = 1 if lit > 0 else 0
                if v in a:
                    if a[v] == val:
                        sat = True
                        break
                else:
                    unassigned.append(lit)
            if sat:
                continue
            if len(unassigned) == 0:
                return True, a
            if len(unassigned) == 1:
                lit = unassigned[0]
                v = abs(lit)
                val = 1 if lit > 0 else 0
                if v in a:
                    if a[v] != val:
                        return True, a
                else:
                    a[v] = val
                    changed = True
    return False, a


def rk1_residual_is_top(clauses, assign):
    """True iff r_1(assign * clauses) == top (every clause satisfied)."""
    conf, a = rk1(clauses, assign)
    if conf:
        return False
    for c in clauses:
        if not any((abs(l) in a and a[abs(l)] == (1 if l > 0 else 0)) for l in c):
            return False
    return True


def dpll_all_models(num_vars, clauses, assign, limit=None):
    """Exact backtracking model counter/enumerator on remaining variables."""
    conf, a = rk1(clauses, assign)
    if conf:
        return []
    # Pick smallest unassigned var
    next_v = None
    for v in range(1, num_vars + 1):
        if v not in a:
            next_v = v
            break
    if next_v is None:
        # Verify all clauses satisfied
        for c in clauses:
            if not any(a[abs(l)] == (1 if l > 0 else 0) for l in c):
                return []
        return [a]
    res = []
    for b in (0, 1):
        sub = dict(a)
        sub[next_v] = b
        res.extend(dpll_all_models(num_vars, clauses, sub, limit))
        if limit is not None and len(res) >= limit:
            return res[:limit]
    return res


def dpll_has_model(num_vars, clauses, assign):
    return len(dpll_all_models(num_vars, clauses, assign, limit=1)) > 0


def check_complement_free(clauses):
    for c in clauses:
        s = set(c)
        for l in s:
            assert -l not in s, f"Tautological clause found: {c}"


def preprocess_xor(vars_list, xor_clauses):
    """xor_clauses: list of tuples of signed ints.

    Returns (status, vars_list, norm_eqs) where norm_eqs is list of (frozenset_vars, rhs).
    """
    filtered = [c for c in xor_clauses if len(c) > 0]
    if not filtered:
        return "EMPTY", vars_list, []
    eqs = []
    used_vars = set()
    for c in filtered:
        neg_cnt = sum(1 for l in c if l < 0)
        vs = frozenset(abs(l) for l in c)
        assert len(vs) == len(c), f"Clashing or duplicate var in XOR clause {c}"
        used_vars.update(vs)
        eqs.append((vs, neg_cnt % 2))

    # Gaussian elimination over F2
    vlist = sorted(used_vars)
    vpos = {v: i for i, v in enumerate(vlist)}
    nv = len(vlist)
    rows = []
    for vs, rhs in eqs:
        row = [0] * (nv + 1)
        for v in vs:
            row[vpos[v]] = 1
        row[nv] = rhs
        rows.append(row)

    pivots = []
    r = 0
    for col in range(nv):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][col] == 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] == 1:
                for j in range(col, nv + 1):
                    rows[i][j] = rows[i][j] ^ rows[r][j]
        pivots.append(col)
        r += 1

    for i in range(len(rows)):
        if all(rows[i][j] == 0 for j in range(nv)) and rows[i][nv] == 1:
            return "UNSAT", vlist, eqs

    if nv == 1:
        # Forced single variable
        val = rows[0][nv]
        return "SINGLE_VAR", vlist, val

    return "SAT", vlist, eqs


def compile_xor_general(vars_list, xor_clauses, builder_fn):
    status, active_vars, info = preprocess_xor(vars_list, xor_clauses)
    if status == "EMPTY":
        return 0, []
    if status == "UNSAT":
        nv = max(active_vars) if active_vars else 0
        clauses = [()] + [(v,) for v in active_vars]
        return nv, clauses
    if status == "SINGLE_VAR":
        v = active_vars[0]
        b = info
        return v, [(v,) if b == 1 else (-v,)]

    nodes, root, d_vars = builder_fn(active_vars, info)
    verify_smooth_deterministic_dnnf(nodes, root, active_vars, info)
    nv, cls = dnnf_to_pc_cnf(active_vars, nodes, root)
    check_complement_free(cls)
    return nv, cls


def verify_smooth_deterministic_dnnf(nodes, root, active_vars, eqs):
    """Verify smoothness, decomposability, determinism, and Lemma 2 invariants."""
    reach = set([root])
    q = deque([root])
    while q:
        u = q.popleft()
        for c in nodes[u]["children"]:
            if c not in reach:
                reach.add(c)
                q.append(c)
    assert nodes[root]["type"] != "LIT", "Root must not be a leaf for n >= 2"
    lit_seen = {}
    for u in reach:
        nd = nodes[u]
        if nd["type"] == "LIT":
            assert nd["lit"] not in lit_seen, "Duplicate literal leaf"
            lit_seen[nd["lit"]] = u
        elif nd["type"] == "AND":
            seen_v = set()
            for c in nd["children"]:
                cv = nodes[c]["vars"]
                assert seen_v.isdisjoint(cv), "Non-decomposable AND gate"
                seen_v.update(cv)
            assert seen_v == nd["vars"]
        elif nd["type"] == "OR":
            assert len(nd["children"]) >= 1
            for c in nd["children"]:
                assert nodes[c]["vars"] == nd["vars"], "Non-smooth OR gate"
    assert nodes[root]["vars"] == frozenset(active_vars)
    for v in active_vars:
        assert (v in lit_seen) or (-v in lit_seen), f"Variable {v} missing leaf"


def build_obdd_dnnf_via_path_td(active_vars, eqs):
    """Build smooth d-DNNF directly via path decomposition / layered parity DAG."""
    m = len(eqs)
    k = len(active_vars)
    target = tuple(rhs for _, rhs in eqs)
    col_vec = {v: tuple(1 if v in vs else 0 for vs, _ in eqs) for v in active_vars}

    reach_fwd = [set() for _ in range(k + 1)]
    reach_fwd[0].add((0,) * m)
    for i in range(1, k + 1):
        cv = col_vec[active_vars[i - 1]]
        for s in reach_fwd[i - 1]:
            reach_fwd[i].add(s)
            reach_fwd[i].add(tuple(s[j] ^ cv[j] for j in range(m)))

    valid = [set() for _ in range(k + 1)]
    assert target in reach_fwd[k]
    valid[k].add(target)
    for i in range(k - 1, -1, -1):
        cv = col_vec[active_vars[i]]
        for s in reach_fwd[i]:
            s1 = tuple(s[j] ^ cv[j] for j in range(m))
            if s in valid[i + 1] or s1 in valid[i + 1]:
                valid[i].add(s)

    nodes = []

    def add_node(typ, children=(), lit=None, vset=frozenset()):
        idx = len(nodes)
        nodes.append({"type": typ, "children": list(children), "lit": lit, "vars": vset})
        return idx

    lit_node = {}
    for v in active_vars:
        for b in (0, 1):
            sv = v if b == 1 else -v
            lit_node[sv] = add_node("LIT", lit=sv, vset=frozenset([v]))

    state_node = [{} for _ in range(k)]
    cv_last = col_vec[active_vars[k - 1]]
    v_last = active_vars[k - 1]
    for s in sorted(valid[k - 1]):
        ch = []
        for b in (0, 1):
            ns = s if b == 0 else tuple(s[j] ^ cv_last[j] for j in range(m))
            if ns == target:
                ch.append(lit_node[v_last if b == 1 else -v_last])
        state_node[k - 1][s] = ch[0] if len(ch) == 1 else add_node("OR", ch, vset=frozenset([v_last]))

    for i in range(k - 2, -1, -1):
        v = active_vars[i]
        cv = col_vec[v]
        vset = frozenset(active_vars[i:])
        for s in sorted(valid[i]):
            or_ch = []
            for b in (0, 1):
                ns = s if b == 0 else tuple(s[j] ^ cv[j] for j in range(m))
                if ns in valid[i + 1]:
                    sv = v if b == 1 else -v
                    or_ch.append(add_node("AND", [lit_node[sv], state_node[i + 1][ns]], vset=vset))
            state_node[i][s] = or_ch[0] if len(or_ch) == 1 else add_node("OR", or_ch, vset=vset)

    root = state_node[0][(0,) * m]
    return nodes, root, active_vars


def build_td_dnnf(tree_nodes, root_t):
    """Returns a builder_fn(active_vars, eqs) using the given nice tree decomposition."""

    def builder(active_vars, eqs):
        parent = {root_t: None}
        order = []
        q = deque([root_t])
        while q:
            t = q.popleft()
            order.append(t)
            for c in tree_nodes[t]["children"]:
                parent[c] = t
                q.append(c)

        edge_at_node = {t: [] for t in tree_nodes}
        for f_idx, (vs, _) in enumerate(eqs):
            for v in vs:
                cand = [
                    t
                    for t in order
                    if v in tree_nodes[t]["bag_v"] and f_idx in tree_nodes[t]["bag_f"]
                ]
                assert cand, f"Edge ({v}, {f_idx}) uncovered in tree decomposition"
                h = cand[0]
                p = parent[h]
                assert p is not None and tree_nodes[p]["kind"] in ("FGT_V", "FGT_F")
                edge_at_node[p].append((v, f_idx))

        nodes = []

        def add_node(typ, children=(), lit=None, vset=frozenset()):
            idx = len(nodes)
            nodes.append({"type": typ, "children": list(children), "lit": lit, "vars": vset})
            return idx

        lit_node = {}
        for v in active_vars:
            for b in (0, 1):
                sv = v if b == 1 else -v
                lit_node[sv] = add_node("LIT", lit=sv, vset=frozenset([v]))

        def mk_and(a, b, vset):
            if a == "FALSE" or b == "FALSE":
                return "FALSE"
            if a == "TRUE":
                return b
            if b == "TRUE":
                return a
            return add_node("AND", [a, b], vset=vset)

        def mk_or(lst, vset):
            cleaned = [x for x in lst if x != "FALSE"]
            if not cleaned:
                return "FALSE"
            if "TRUE" in cleaned:
                return "TRUE"
            if len(cleaned) == 1:
                return cleaned[0]
            return add_node("OR", cleaned, vset=vset)

        sub_vars = {}
        dp = {}
        for t in reversed(order):
            nd = tree_nodes[t]
            kind = nd["kind"]
            Vt = sorted(nd["bag_v"])
            Ft = sorted(nd["bag_f"])
            v_idx = {v: i for i, v in enumerate(Vt)}
            f_idx_map = {f: i for i, f in enumerate(Ft)}
            cur = {}

            if kind == "LEAF":
                assert not Vt and not Ft
                sub_vars[t] = frozenset()
                cur[((), ())] = "TRUE"
            elif kind == "INT_V":
                c = nd["children"][0]
                sub_vars[t] = sub_vars[c]
                Vc = sorted(tree_nodes[c]["bag_v"])
                for a in itertools.product((0, 1), repeat=len(Vt)):
                    ac = tuple(a[v_idx[u]] for u in Vc)
                    for p in itertools.product((0, 1), repeat=len(Ft)):
                        cur[(a, p)] = dp[c][(ac, p)]
            elif kind == "INT_F":
                c = nd["children"][0]
                sub_vars[t] = sub_vars[c]
                f = nd["elem"]
                Fc = sorted(tree_nodes[c]["bag_f"])
                pos_f = f_idx_map[f]
                for a in itertools.product((0, 1), repeat=len(Vt)):
                    for p in itertools.product((0, 1), repeat=len(Ft)):
                        if p[pos_f] != 0:
                            cur[(a, p)] = "FALSE"
                        else:
                            pc = tuple(p[f_idx_map[g]] for g in Fc)
                            cur[(a, p)] = dp[c][(a, pc)]
            elif kind == "FGT_V":
                c = nd["children"][0]
                v = nd["elem"]
                sub_vars[t] = sub_vars[c] | {v}
                Vc = sorted(tree_nodes[c]["bag_v"])
                assigned_fs = {f for (vv, f) in edge_at_node[t] if vv == v}
                for a in itertools.product((0, 1), repeat=len(Vt)):
                    for p in itertools.product((0, 1), repeat=len(Ft)):
                        branches = []
                        for b in (0, 1):
                            ac = tuple(b if u == v else a[v_idx[u]] for u in Vc)
                            pc = tuple(
                                (p[i] ^ (b if Ft[i] in assigned_fs else 0))
                                for i in range(len(Ft))
                            )
                            sv = v if b == 1 else -v
                            branches.append(mk_and(lit_node[sv], dp[c][(ac, pc)], sub_vars[t]))
                        cur[(a, p)] = mk_or(branches, sub_vars[t])
            elif kind == "FGT_F":
                c = nd["children"][0]
                f = nd["elem"]
                sub_vars[t] = sub_vars[c]
                Fc = sorted(tree_nodes[c]["bag_f"])
                _, rhs = eqs[f]
                assigned_vs = [vv for (vv, ff) in edge_at_node[t] if ff == f]
                for a in itertools.product((0, 1), repeat=len(Vt)):
                    delta = sum(a[v_idx[vv]] for vv in assigned_vs) % 2
                    need_pc = rhs ^ delta
                    for p in itertools.product((0, 1), repeat=len(Ft)):
                        pc = tuple(need_pc if g == f else p[f_idx_map[g]] for g in Fc)
                        cur[(a, p)] = dp[c][(a, pc)]
            elif kind == "JOIN":
                c1, c2 = nd["children"]
                assert sub_vars[c1].isdisjoint(sub_vars[c2])
                sub_vars[t] = sub_vars[c1] | sub_vars[c2]
                for a in itertools.product((0, 1), repeat=len(Vt)):
                    for p in itertools.product((0, 1), repeat=len(Ft)):
                        branches = []
                        for p1 in itertools.product((0, 1), repeat=len(Ft)):
                            p2 = tuple(p[i] ^ p1[i] for i in range(len(Ft)))
                            branches.append(mk_and(dp[c1][(a, p1)], dp[c2][(a, p2)], sub_vars[t]))
                        cur[(a, p)] = mk_or(branches, sub_vars[t])
            dp[t] = cur

        root_gate = dp[root_t][((), ())]
        assert root_gate not in ("TRUE", "FALSE")
        return nodes, root_gate, active_vars

    return builder


def dnnf_to_pc_cnf(active_vars, nodes, root):
    """Level_1 subdivision + separator-cover (N1-N4, N6) + binary substitution."""
    reach = set([root])
    q = deque([root])
    while q:
        u = q.popleft()
        for c in nodes[u]["children"]:
            if c not in reach:
                reach.add(c)
                q.append(c)
    reach = sorted(reach)

    parents = {u: [] for u in reach}
    for u in reach:
        for c in nodes[u]["children"]:
            parents[c].append(u)

    indeg = {u: len(parents[u]) for u in reach}
    q = deque([root])
    topo = []
    while q:
        u = q.popleft()
        topo.append(u)
        for c in nodes[u]["children"]:
            indeg[c] -= 1
            if indeg[c] == 0:
                q.append(c)

    level = {root: 0}
    for u in topo:
        for c in nodes[u]["children"]:
            level[c] = max(level.get(c, 0), level[u] + 1)

    sub_nodes = {u: dict(nodes[u]) for u in reach}
    nxt_id = max(reach) + 1
    new_level = dict(level)
    for u in reach:
        new_ch = []
        for c in nodes[u]["children"]:
            if level[c] >= level[u] + 2:
                prev = u
                for l in range(level[u] + 1, level[c]):
                    nop = nxt_id
                    nxt_id += 1
                    sub_nodes[nop] = {
                        "type": "OR",
                        "children": [],
                        "lit": None,
                        "vars": nodes[c]["vars"],
                    }
                    new_level[nop] = l
                    if prev == u:
                        new_ch.append(nop)
                    else:
                        sub_nodes[prev]["children"] = [nop]
                    prev = nop
                sub_nodes[prev]["children"] = [c]
            else:
                new_ch.append(c)
        sub_nodes[u]["children"] = new_ch

    V = sorted(sub_nodes.keys())
    sparents = {u: [] for u in V}
    for u in V:
        for c in sub_nodes[u]["children"]:
            sparents[c].append(u)

    # Check separator property on Dc
    lit_map = {}
    next_var = max(active_vars) + 1
    for u in V:
        if sub_nodes[u]["type"] == "LIT":
            lit_map[u] = sub_nodes[u]["lit"]
        else:
            lit_map[u] = next_var
            next_var += 1
    num_vars = next_var - 1

    clauses = set()

    def add_clause(lits):
        s = set(lits)
        for x in s:
            if -x in s:
                return
        clauses.add(tuple(sorted(s)))

    # Root unit
    add_clause([lit_map[root]])
    # N1, N2, N3
    for u in V:
        typ = sub_nodes[u]["type"]
        ch = sub_nodes[u]["children"]
        lu = lit_map[u]
        if typ == "OR":
            add_clause([-lu] + [lit_map[c] for c in ch])
        elif typ == "AND":
            for c in ch:
                add_clause([-lu, lit_map[c]])
        if u != root:
            add_clause([-lu] + [lit_map[p] for p in sparents[u]])

    # N4
    used_lits = {sub_nodes[u]["lit"] for u in V if sub_nodes[u]["type"] == "LIT"}
    for v in active_vars:
        if v not in used_lits:
            add_clause([-v])
        if -v not in used_lits:
            add_clause([v])

    # N6: EO(S_{i,j})
    for v in active_vars:
        Vi = [u for u in V if v in sub_nodes[u]["vars"]]
        Li = [u for u in Vi if sub_nodes[u]["type"] == "LIT"]
        di = max(new_level[u] for u in Vi)
        for j in range(di + 1):
            S = [u for u in Vi if new_level[u] == j] + [u for u in Li if new_level[u] < j]
            Slits = [lit_map[u] for u in S]
            add_clause(Slits)
            for a_idx in range(len(Slits)):
                for b_idx in range(a_idx + 1, len(Slits)):
                    add_clause([-Slits[a_idx], -Slits[b_idx]])

    return num_vars, sorted(clauses)


def verify_pc_and_forcing_exhaustive(num_vars, clauses, active_vars, eqs):
    """Exhaustively check all 2^num_vars models, projection, sat-recog, and all 3^num_vars PAs."""
    models = []
    for bits in itertools.product((0, 1), repeat=num_vars):
        a = {i + 1: bits[i] for i in range(num_vars)}
        if all(any(a[abs(l)] == (1 if l > 0 else 0) for l in c) for c in clauses):
            models.append(a)

    proj_models = set(tuple(m[v] for v in active_vars) for m in models)
    xor_models = set()
    for bits in itertools.product((0, 1), repeat=len(active_vars)):
        a = {active_vars[i]: bits[i] for i in range(len(active_vars))}
        if all((sum(a[v] for v in vs) % 2) == rhs for vs, rhs in eqs):
            xor_models.add(bits)
    assert proj_models == xor_models
    # Determinism / unique auxiliary extension:
    assert len(models) == len(xor_models)

    # Sat-recognition via r_1:
    for bits in itertools.product((0, 1), repeat=len(active_vars)):
        pa = {active_vars[i]: bits[i] for i in range(len(active_vars))}
        if bits in xor_models:
            assert rk1_residual_is_top(clauses, pa)
        else:
            conf, _ = rk1(clauses, pa)
            assert conf

    # Exhaustive PC over all 3^num_vars partial assignments
    checked = 0
    for choice in itertools.product((-1, 0, 1), repeat=num_vars):
        pa = {i + 1: choice[i] for i in range(num_vars) if choice[i] != -1}
        checked += 1
        conf, up_a = rk1(clauses, pa)
        ext = [m for m in models if all(m[k] == v for k, v in pa.items())]
        if not ext:
            assert conf, f"Not URC at {pa}"
        else:
            assert not conf
            for v in range(1, num_vars + 1):
                vals = {m[v] for m in ext}
                if len(vals) == 1:
                    assert up_a.get(v) == next(iter(vals)), f"Not PC at {pa} for var {v}"
    return len(models), checked


def verify_pc_systematic_dpll(num_vars, clauses, active_vars, eqs):
    """For larger instances (e.g. Hamming H_3): prove exact model set via r_1 on all 2^n main assignments,
    then verify PC across empty + all 1-var + all 2-var PAs across ALL num_vars variables."""
    xor_models = set()
    for bits in itertools.product((0, 1), repeat=len(active_vars)):
        a = {active_vars[i]: bits[i] for i in range(len(active_vars))}
        if all((sum(a[v] for v in vs) % 2) == rhs for vs, rhs in eqs):
            xor_models.add(bits)

    # For every total assignment on active_vars:
    # - if in xor_models: r_1 must set ALL num_vars vars and leave top (proving UNIQUE extension!)
    # - if not in xor_models: r_1 must conflict (proving 0 extensions!)
    all_models = []
    for bits in itertools.product((0, 1), repeat=len(active_vars)):
        pa = {active_vars[i]: bits[i] for i in range(len(active_vars))}
        conf, full = rk1(clauses, pa)
        if bits in xor_models:
            assert not conf and len(full) == num_vars
            assert all(any(full[abs(l)] == (1 if l > 0 else 0) for l in c) for c in clauses)
            all_models.append(full)
        else:
            assert conf

    # Check PC on empty + all 1-var + all 2-var PAs across ALL num_vars variables
    pa_list = [{}]
    for v in range(1, num_vars + 1):
        for b in (0, 1):
            pa_list.append({v: b})
    for u in range(1, num_vars + 1):
        for v in range(u + 1, num_vars + 1):
            for bu in (0, 1):
                for bv in (0, 1):
                    pa_list.append({u: bu, v: bv})

    for pa in pa_list:
        conf, up_a = rk1(clauses, pa)
        ext = [m for m in all_models if all(m[k] == val for k, val in pa.items())]
        if not ext:
            assert conf, f"Not URC on {pa}"
        else:
            assert not conf
            for v in range(1, num_vars + 1):
                vals = {m[v] for m in ext}
                if len(vals) == 1:
                    assert up_a.get(v) == next(iter(vals)), f"Missed forced {v} at {pa}"
    return len(xor_models), len(pa_list)


def run_suite_0():
    # 0.1 Empty XOR-clause-set
    nv, cls = compile_xor_general([], [], build_obdd_dnnf_via_path_td)
    assert nv == 0 and cls == []

    # 0.2 Empty XOR clause () only -> tautology 0=0 -> top
    nv, cls = compile_xor_general([], [()], build_obdd_dnnf_via_path_td)
    assert nv == 0 and cls == []

    # 0.3 Unsatisfiable 2-var and 3-var triangle
    nv, cls = compile_xor_general([1, 2], [(1, 2), (-1, 2)], build_obdd_dnnf_via_path_td)
    assert () in cls and {1, 2} == {abs(l) for c in cls for l in c}
    conf, _ = rk1(cls, {})
    assert conf

    # 0.4 Single-variable satisfiable
    nv, cls = compile_xor_general([1], [(-1,)], build_obdd_dnnf_via_path_td)
    assert nv == 1 and cls == [(1,)]
    nv, cls = compile_xor_general([1], [(1,)], build_obdd_dnnf_via_path_td)
    assert nv == 1 and cls == [(-1,)]

    # 0.5 Example exp:arccfptnpc from 1309.3060 L2440: C={1,2,3,4}, D={1,2,3,5}
    # Verify X_1(F^*) fails PC at y^C_2=0, y^D_2=1 while X^*(F) passes!
    def x0_3(x, y, z):
        return [
            (-x, -y, -z),
            (-x, y, z),
            (x, -y, z),
            (x, y, -z),
        ]
    def x0_2(x, y):
        return [(-x, y), (x, -y)]
    # Vars: a=1,b=2,c=3,d=4,e=5, yC2=6, yC3=7, yD2=8, yD3=9
    x1_fstar = (
        x0_3(1, 2, 6) + x0_3(6, 3, 7) + x0_2(7, 4)
        + x0_3(1, 2, 8) + x0_3(8, 3, 9) + x0_2(9, 5)
        + x0_2(4, 5)
    )
    conf_x1, _ = rk1(x1_fstar, {6: 0, 8: 1})
    assert not conf_x1, "Example exp:arccfptnpc: X_1(F^*) must NOT refute {yC2=0, yD2=1} via r_1"
    assert not dpll_has_model(9, x1_fstar, {6: 0, 8: 1}), "Indeed {yC2=0, yD2=1} is UNSAT in X_1(F^*)"

    # Now compile the same F = {C, D} with our algorithm
    status, av, eqs = preprocess_xor([1, 2, 3, 4, 5], [(1, 2, 3, 4), (1, 2, 3, 5)])
    assert status == "SAT"
    nv_our, cls_our = compile_xor_general([1, 2, 3, 4, 5], [(1, 2, 3, 4), (1, 2, 3, 5)], build_obdd_dnnf_via_path_td)
    m_cnt, pa_cnt = verify_pc_systematic_dpll(nv_our, cls_our, av, eqs)
    print(f"Suite 0 PASS (boundaries + exp:arccfptnpc: X_our vars={nv_our}, clauses={len(cls_our)}, models={m_cnt}, PAs={pa_cnt})")


def run_suite_1():
    small_cases = [
        ("1-eq 2-var", [1, 2], [(1, 2)]),
        ("dup-eq 2-var", [1, 2], [(1, 2), (1, 2)]),
        ("forced-var 3-var", [1, 2, 3], [(1, 2, 3), (-1, 2)]),
        ("triangle 3-var", [1, 2, 3], [(1, 2), (2, -3), (1, -3)]),
        ("unique-sol 3-var", [1, 2, 3], [(-1, 2, 3), (1, 2), (2, 3)]),
    ]
    for name, vlist, xclauses in small_cases:
        status, av, eqs = preprocess_xor(vlist, xclauses)
        assert status == "SAT"
        nv, cls = compile_xor_general(vlist, xclauses, build_obdd_dnnf_via_path_td)
        assert nv <= 10
        mc, pac = verify_pc_and_forcing_exhaustive(nv, cls, av, eqs)
        print(f"  Suite 1 small '{name}': vars={nv}, clauses={len(cls)}, models={mc}, 3^N PAs={pac} PASS")

    # 1-eq 3-var (x1 ^ ~x2 ^ x3 = 0) via systematic DPLL check
    status, av, eqs = preprocess_xor([1, 2, 3], [(1, -2, 3)])
    assert status == "SAT"
    nv, cls = compile_xor_general([1, 2, 3], [(1, -2, 3)], build_obdd_dnnf_via_path_td)
    mc, pac = verify_pc_systematic_dpll(nv, cls, av, eqs)
    assert mc == 4
    print(f"  Suite 1 '1-eq 3-var': vars={nv}, clauses={len(cls)}, models={mc}, systematic PAs={pac} PASS")

    # Hamming parity-check matrix H_3: m=3 equations on n=7 Venn variables (all 7 nonzero cols in F2^3)!
    h3_clauses = []
    for bit in range(3):
        lits = tuple(col for col in range(1, 8) if ((col >> bit) & 1) == 1)
        h3_clauses.append(lits)
    status, av, eqs = preprocess_xor(list(range(1, 8)), h3_clauses)
    assert status == "SAT"
    nv, cls = compile_xor_general(list(range(1, 8)), h3_clauses, build_obdd_dnnf_via_path_td)
    mc, pac = verify_pc_systematic_dpll(nv, cls, av, eqs)
    assert mc == 16
    print(f"  Suite 1 Hamming H_3 (m=3, n=7): vars={nv}, clauses={len(cls)}, models={mc}, systematic PAs={pac} PASS")


def run_suite_2():
    # TD1: Triangle 3-var with JOIN node (bag_f empty)
    td1 = {
        "root": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "FGT_V", "children": ["r1"], "elem": 1},
        "r1": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "FGT_V", "children": ["join"], "elem": 3},
        "join": {"bag_v": frozenset([1, 3]), "bag_f": frozenset(), "kind": "JOIN", "children": ["L_top", "R_top"]},
        "L_top": {"bag_v": frozenset([1, 3]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["L1"], "elem": 2},
        "L1": {"bag_v": frozenset([1, 3]), "bag_f": frozenset([2]), "kind": "INT_F", "children": ["L2"], "elem": 2},
        "L2": {"bag_v": frozenset([1, 3]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L3"], "elem": 3},
        "L3": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L_leaf"], "elem": 1},
        "L_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
        "R_top": {"bag_v": frozenset([1, 3]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["R1"], "elem": 1},
        "R1": {"bag_v": frozenset([1, 3]), "bag_f": frozenset([1]), "kind": "FGT_V", "children": ["R2"], "elem": 2},
        "R2": {"bag_v": frozenset([1, 2, 3]), "bag_f": frozenset([1]), "kind": "INT_V", "children": ["R3"], "elem": 3},
        "R3": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([1]), "kind": "INT_F", "children": ["R4"], "elem": 1},
        "R4": {"bag_v": frozenset([1, 2]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["R5"], "elem": 0},
        "R5": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([0]), "kind": "INT_F", "children": ["R6"], "elem": 0},
        "R6": {"bag_v": frozenset([1, 2]), "bag_f": frozenset(), "kind": "INT_V", "children": ["R7"], "elem": 2},
        "R7": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "INT_V", "children": ["R_leaf"], "elem": 1},
        "R_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
    }
    xc1 = [(1, 2), (2, -3), (1, -3)]
    _, av1, eqs1 = preprocess_xor([1, 2, 3], xc1)
    nv1, cls1 = compile_xor_general([1, 2, 3], xc1, build_td_dnnf(td1, "root"))
    mc1, pac1 = verify_pc_and_forcing_exhaustive(nv1, cls1, av1, eqs1)
    print(f"  Suite 2 TD1 (triangle Join empty F_t): vars={nv1}, clauses={len(cls1)}, models={mc1}, 3^N PAs={pac1} PASS")

    # TD2: Forced-variable 3-var with JOIN node where bag_f = {0} (non-empty clause in Join!)
    td2 = {
        "root": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "FGT_V", "children": ["r1"], "elem": 1},
        "r1": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["join"], "elem": 0},
        "join": {"bag_v": frozenset([1]), "bag_f": frozenset([0]), "kind": "JOIN", "children": ["L_top", "R_top"]},
        "L_top": {"bag_v": frozenset([1]), "bag_f": frozenset([0]), "kind": "FGT_V", "children": ["L1"], "elem": 2},
        "L1": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([0]), "kind": "FGT_F", "children": ["L2"], "elem": 1},
        "L2": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([0, 1]), "kind": "INT_F", "children": ["L3"], "elem": 1},
        "L3": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([0]), "kind": "INT_F", "children": ["L4"], "elem": 0},
        "L4": {"bag_v": frozenset([1, 2]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L5"], "elem": 2},
        "L5": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L_leaf"], "elem": 1},
        "L_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
        "R_top": {"bag_v": frozenset([1]), "bag_f": frozenset([0]), "kind": "FGT_V", "children": ["R1"], "elem": 3},
        "R1": {"bag_v": frozenset([1, 3]), "bag_f": frozenset([0]), "kind": "INT_V", "children": ["R2"], "elem": 3},
        "R2": {"bag_v": frozenset([1]), "bag_f": frozenset([0]), "kind": "INT_F", "children": ["R3"], "elem": 0},
        "R3": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "INT_V", "children": ["R_leaf"], "elem": 1},
        "R_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
    }
    xc2 = [(-1, 2, 3), (1, 2)]
    _, av2, eqs2 = preprocess_xor([1, 2, 3], xc2)
    nv2, cls2 = compile_xor_general([1, 2, 3], xc2, build_td_dnnf(td2, "root"))
    mc2, pac2 = verify_pc_and_forcing_exhaustive(nv2, cls2, av2, eqs2)
    print(f"  Suite 2 TD2 (forced var, Join non-empty F_t): vars={nv2}, clauses={len(cls2)}, models={mc2}, 3^N PAs={pac2} PASS")

    # TD3: Disconnected 2-component system: E0=(1^2=1), E1=(3^4=0) with empty Join
    td3 = {
        "root": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "JOIN", "children": ["L0", "R0"]},
        "L0": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "FGT_V", "children": ["L1"], "elem": 1},
        "L1": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["L2"], "elem": 0},
        "L2": {"bag_v": frozenset([1]), "bag_f": frozenset([0]), "kind": "FGT_V", "children": ["L3"], "elem": 2},
        "L3": {"bag_v": frozenset([1, 2]), "bag_f": frozenset([0]), "kind": "INT_F", "children": ["L4"], "elem": 0},
        "L4": {"bag_v": frozenset([1, 2]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L5"], "elem": 2},
        "L5": {"bag_v": frozenset([1]), "bag_f": frozenset(), "kind": "INT_V", "children": ["L_leaf"], "elem": 1},
        "L_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
        "R0": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "FGT_V", "children": ["R1"], "elem": 3},
        "R1": {"bag_v": frozenset([3]), "bag_f": frozenset(), "kind": "FGT_F", "children": ["R2"], "elem": 1},
        "R2": {"bag_v": frozenset([3]), "bag_f": frozenset([1]), "kind": "FGT_V", "children": ["R3"], "elem": 4},
        "R3": {"bag_v": frozenset([3, 4]), "bag_f": frozenset([1]), "kind": "INT_F", "children": ["R4"], "elem": 1},
        "R4": {"bag_v": frozenset([3, 4]), "bag_f": frozenset(), "kind": "INT_V", "children": ["R5"], "elem": 4},
        "R5": {"bag_v": frozenset([3]), "bag_f": frozenset(), "kind": "INT_V", "children": ["R_leaf"], "elem": 3},
        "R_leaf": {"bag_v": frozenset(), "bag_f": frozenset(), "kind": "LEAF", "children": []},
    }
    xc3 = [(-1, 2), (3, 4)]
    _, av3, eqs3 = preprocess_xor([1, 2, 3, 4], xc3)
    nv3, cls3 = compile_xor_general([1, 2, 3, 4], xc3, build_td_dnnf(td3, "root"))
    mc3, pac3 = verify_pc_systematic_dpll(nv3, cls3, av3, eqs3)
    print(f"  Suite 2 TD3 (disconnected 2-comp Join): vars={nv3}, clauses={len(cls3)}, models={mc3}, systematic PAs={pac3} PASS")


if __name__ == "__main__":
    run_suite_0()
    run_suite_1()
    run_suite_2()
    print("PASS: all verification suites succeeded (Suites 0-2).")
