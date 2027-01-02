"""Independent pure-integer verifier for Kroll-Pichler-Skritek (ICDT 2016).

Verifies PROOF.md (doi:10.4230/LIPIcs.ICDT.2016.22) proving D[W[1]]-completeness
of p-Max-Eval(l-TW(k) cap SBI(c)) for k>=1, c>=2 (and membership for all wdPTs):
(a) exact wdPT validator (well-designedness, l-TW(1), SBI(2)), T_mu, and
    brute-force p-Max-Eval evaluator (incl. dom(mu) not subset x_bar, dom(mu)=empty,
    ground atoms);
(b) D[W[1]] membership reduction (m_i-partite atom-tuple graphs handling arity 3,
    constants, repeated vars, self-joins, ground-atom YES/NO short-circuits, apex
    padding to K=max_i m_i, and disjoint union) vs brute-force p-Max-Eval on
    >= 20 concrete (p, D, mu) instances, PLUS negative control showing complete
    join fails on H_1=K_2, H_2=E_2, k=2 (and K_1+K_3=K_4);
(c) p-Clique & co-p-Clique -> p-Max-Eval(l-TW(1) cap SBI(2)) hardness reduction
    on >= 20 concrete (G_1, d_1, G_2, d_2) instances (all 4 truth combinations,
    plus mixed degenerate cases with d_1, d_2 <= 1 and V_i = empty handled via
    O(1) forced-NO + (K_2, 2)/(E_2, 2) padding with ZERO clique oracle calls),
    confirming exact equivalence, well-designedness, l-TW(1), and SBI(2).
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "pow",
        "float",
        "complex",
        "eval",
        "exec",
        "compile",
        "input",
        "__import__",
    }
    node_count = 0
    open_calls = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("Forbidden division operator")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls += 1
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
        elif isinstance(node, ast.FunctionDef) and node.name == "hardness_reduce":
            for sub in ast.walk(node):
                if isinstance(sub, ast.Name) and sub.id == "has_k_clique":
                    raise AssertionError("hardness_reduce must not call has_k_clique")
    if open_calls != 1:
        raise AssertionError("Expected open_calls==1, got " + str(open_calls))
    return node_count


# =============================================================================
# wdPT representation:
#   term: ("v", var_name) | ("c", const_val)
#   atom: (rel_name, tuple_of_terms)
#   wdpt: (root_id, parent_dict{nid->parent_or_None}, atoms_dict{nid->tuple_of_atoms},
#          free_vars_frozenset)
#   db:   dict rel_name -> frozenset_of_tuples
# =============================================================================


def atom_vars(atom):
    return frozenset(t[1] for t in atom[1] if t[0] == "v")


def node_vars(atoms):
    acc = set()
    for a in atoms:
        acc |= atom_vars(a)
    return frozenset(acc)


def is_well_designed(wdpt):
    root, par, atoms, free_v = wdpt
    nids = tuple(par.keys())
    assert root in par and par[root] is None
    all_v = set()
    nv = {}
    for nid in nids:
        nv[nid] = node_vars(atoms[nid])
        all_v |= nv[nid]
    if not (free_v <= all_v):
        return False
    # Build undirected tree adjacency
    adj = {nid: [] for nid in nids}
    for nid, p in par.items():
        if p is not None:
            adj[nid].append(p)
            adj[p].append(nid)
    for v in all_v:
        occ = {nid for nid in nids if v in nv[nid]}
        start = next(iter(occ))
        seen = {start}
        stk = [start]
        while stk:
            cur = stk.pop()
            for nb in adj[cur]:
                if nb in occ and nb not in seen:
                    seen.add(nb)
                    stk.append(nb)
        if seen != occ:
            return False
    return True


def is_forest(verts, edges):
    adj = {v: set() for v in verts}
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    vis = set()
    for start in verts:
        if start in vis:
            continue
        stk = [(start, None)]
        vis.add(start)
        while stk:
            u, p = stk.pop()
            for w in adj[u]:
                if w == p:
                    continue
                if w in vis:
                    return False
                vis.add(w)
                stk.append((w, u))
    return True


def is_ltw1(wdpt):
    """Exact TW <= 1 check: every node's Gaifman graph is a forest."""
    _root, _par, atoms, _fv = wdpt
    for _nid, ats in atoms.items():
        vs = node_vars(ats)
        edges = []
        for a in ats:
            av = sorted(atom_vars(a))
            for i in range(len(av)):
                for j in range(i + 1, len(av)):
                    edges.append((av[i], av[j]))
        if not is_forest(vs, edges):
            return False
    return True


def max_interface(wdpt):
    _root, par, atoms, _fv = wdpt
    nids = tuple(par.keys())
    nv = {nid: node_vars(atoms[nid]) for nid in nids}
    best = 0
    for i in range(len(nids)):
        for j in range(i + 1, len(nids)):
            sz = len(nv[nids[i]] & nv[nids[j]])
            if sz > best:
                best = sz
    return best


def all_rooted_subtrees(wdpt):
    root, par, _atoms, _fv = wdpt
    nids = sorted(par.keys())
    others = [n for n in nids if n != root]
    out = []
    for mask in range(1 << len(others)):
        chosen = {root}
        for i, nid in enumerate(others):
            if (mask >> i) & 1:
                chosen.add(nid)
        ok = True
        for nid in chosen:
            if nid != root and par[nid] not in chosen:
                ok = False
                break
        if ok:
            out.append(frozenset(chosen))
    return tuple(out)


def cq_homomorphisms(atom_list, db, fixed_mu=None):
    """Return list of dict var->val matching all atoms in atom_list extending fixed_mu."""
    base = {} if fixed_mu is None else dict(fixed_mu)
    results = []

    def backtrack(idx, env):
        if idx == len(atom_list):
            results.append(frozenset(env.items()))
            return
        rel, terms = atom_list[idx]
        rel_tups = db.get(rel, frozenset())
        for tup in rel_tups:
            if len(tup) != len(terms):
                continue
            added = []
            ok = True
            for ti, tm in enumerate(terms):
                val = tup[ti]
                if tm[0] == "c":
                    if val != tm[1]:
                        ok = False
                        break
                else:
                    vn = tm[1]
                    if vn in env:
                        if env[vn] != val:
                            ok = False
                            break
                    else:
                        env[vn] = val
                        added.append(vn)
            if ok:
                backtrack(idx + 1, env)
            for vn in added:
                del env[vn]

    backtrack(0, base)
    return set(results)


def brute_p_max_eval(wdpt, db, mu):
    """Exact brute-force p-Max-Eval: is mu in p_m(D)?"""
    assert is_well_designed(wdpt)
    _root, _par, atoms, free_v = wdpt
    mu_fs = frozenset(mu.items())
    if not (set(mu.keys()) <= set(free_v)):
        return False
    all_homs = set()
    for st in all_rooted_subtrees(wdpt):
        at_list = []
        for nid in sorted(st):
            at_list.extend(atoms[nid])
        all_homs |= cq_homomorphisms(at_list, db)
    # Maximal homomorphisms (group by domain size descending for fast exact pruning)
    by_len = {}
    for h in all_homs:
        by_len.setdefault(len(h), []).append(h)
    lens_desc = sorted(by_len.keys(), reverse=True)
    max_homs = []
    for ln in lens_desc:
        larger = max_homs[:]
        for h in by_len[ln]:
            if not any(h < h2 for h2 in larger):
                max_homs.append(h)
    # p(D) = {nu|_{free_v} : nu maximal}
    p_d = {frozenset((k, v) for k, v in h if k in free_v) for h in max_homs}
    # p_m(D) = subset-maximal elements of p(D)
    p_m = {m for m in p_d if not any(len(m2) > len(m) and m < m2 for m2 in p_d)}
    return mu_fs in p_m


# =============================================================================
# D[W[1]] membership reduction (PROOF.md Section 3)
# =============================================================================


def has_k_clique(n_verts, edges_set, k):
    if k == 0:
        return True
    if k > n_verts:
        return False
    adj = [0] * n_verts
    for u, v in edges_set:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u

    def rec(start, picked, cand_mask):
        if picked == k:
            return True
        if k - picked > n_verts - start:
            return False
        for v in range(start, n_verts):
            if (cand_mask >> v) & 1:
                if rec(v + 1, picked + 1, cand_mask & adj[v]):
                    return True
        return False

    return rec(0, 0, (1 << n_verts) - 1)


def disjunction_to_clique(subtrees_atoms, db, mu, complete_join_bug=False):
    """Exact PROOF.md Section 3 Step 2 reduction -> (n_verts, edges_set, K)."""
    surviving = []
    for at_list in subtrees_atoms:
        non_ground = []
        dead = False
        for rel, terms in at_list:
            new_t = tuple(("c", mu[t[1]]) if (t[0] == "v" and t[1] in mu) else t for t in terms)
            if all(t[0] == "c" for t in new_t):
                c_tup = tuple(t[1] for t in new_t)
                if c_tup not in db.get(rel, frozenset()):
                    dead = True
                    break
            else:
                non_ground.append((rel, new_t))
        if dead:
            continue
        if not non_ground:
            return (1, set(), 1)  # Trivial YES (K_1, 1)
        surviving.append(non_ground)

    if not surviving:
        return (1, set(), 2)  # Trivial NO (K_1, 2)

    k_max = max(len(ng) for ng in surviving)
    total_v = 0
    edges = set()
    comp_ranges = []
    for ng in surviving:
        m_i = len(ng)
        v_start = total_v
        verts = []  # (vid, r, terms, tuple_val)
        for r, (rel, terms) in enumerate(ng):
            for tup in db.get(rel, frozenset()):
                if len(tup) != len(terms):
                    continue
                ok = True
                seen_v = {}
                for ti, tm in enumerate(terms):
                    if tm[0] == "c":
                        if tup[ti] != tm[1]:
                            ok = False
                            break
                    else:
                        vn = tm[1]
                        if vn in seen_v:
                            if seen_v[vn] != tup[ti]:
                                ok = False
                                break
                        else:
                            seen_v[vn] = tup[ti]
                if ok:
                    vid = total_v
                    total_v += 1
                    verts.append((vid, r, terms, tup))
        # Edges inside H_i
        for i1 in range(len(verts)):
            id1, r1, ts1, tp1 = verts[i1]
            for i2 in range(i1 + 1, len(verts)):
                id2, r2, ts2, tp2 = verts[i2]
                if r1 == r2:
                    continue
                m1 = {ts1[h][1]: tp1[h] for h in range(len(ts1)) if ts1[h][0] == "v"}
                ok = True
                for h in range(len(ts2)):
                    if ts2[h][0] == "v":
                        vn = ts2[h][1]
                        if vn in m1 and m1[vn] != tp2[h]:
                            ok = False
                            break
                if ok:
                    edges.add((id1, id2))
        # Apex padding: K - m_i fresh vertices adjacent to all of H_i and each other
        apex_ids = []
        for _ in range(k_max - m_i):
            aid = total_v
            total_v += 1
            for vid, _, _, _ in verts:
                edges.add((aid, vid))
            for prev in apex_ids:
                edges.add((prev, aid))
            apex_ids.append(aid)
        comp_ranges.append((v_start, total_v))

    if complete_join_bug:
        for i in range(len(comp_ranges)):
            for j in range(i + 1, len(comp_ranges)):
                for u in range(comp_ranges[i][0], comp_ranges[i][1]):
                    for v in range(comp_ranges[j][0], comp_ranges[j][1]):
                        edges.add((u, v))
    return (total_v, edges, k_max)


def d_w1_reduction(wdpt, db, mu):
    root, par, atoms, free_v = wdpt
    if not (set(mu.keys()) <= set(free_v)):
        return ((1, set(), 2), (2, {(0, 1)}, 2))  # NO in both
    # Build T_mu
    def path_to_root(nid):
        s = set()
        cur = nid
        while cur is not None:
            s.add(cur)
            cur = par[cur]
        return s

    t_mu = {root}
    for x in mu:
        occ = [nid for nid in par if x in node_vars(atoms[nid])]
        # Closest node to root: minimum path length
        nx = min(occ, key=lambda nid: len(path_to_root(nid)))
        t_mu |= path_to_root(nx)

    def collect_atoms(st):
        out = []
        for nid in sorted(st):
            out.extend(atoms[nid])
        return tuple(out)

    f1 = []
    for st in all_rooted_subtrees(wdpt):
        vs = set()
        for nid in st:
            vs |= node_vars(atoms[nid])
        if (vs & free_v) == set(mu.keys()):
            f1.append(collect_atoms(st))

    f2 = []
    for m_nid in sorted(par):
        if node_vars(atoms[m_nid]) & (free_v - set(mu.keys())):
            f2.append(collect_atoms(t_mu | path_to_root(m_nid)))

    g1 = disjunction_to_clique(f1, db, mu)
    g2 = disjunction_to_clique(f2, db, mu)
    return (g1, g2)


# =============================================================================
# Hardness reduction: p-Clique & co-p-Clique -> p-Max-Eval(l-TW(1) cap SBI(2))
# =============================================================================


def hardness_reduce(n1, e1, d1, n2, e2, d2):
    # Forced-NO degenerate cases (O(1), zero clique oracle):
    if (d1 >= 1 and n1 == 0) or d2 == 0 or (d2 == 1 and n2 > 0):
        p0 = ("R", {"R": None}, {"R": (("B", (("v", "w"),)),)}, frozenset(("w",)))
        d0 = {"B": frozenset(((1,),))}
        return (p0, d0, {})

    # O(1) normalization of remaining degenerate cases into d1,d2 >= 2, n1,n2 >= 1:
    if d1 == 0 or (d1 == 1 and n1 > 0):
        n1, e1, d1 = 2, frozenset(((0, 1),)), 2  # fixed YES: (K_2, 2)
    if d2 >= 1 and n2 == 0:
        n2, e2, d2 = 2, frozenset(), 2  # fixed NO: (E_2, 2)
    assert d1 >= 2 and d2 >= 2 and n1 >= 1 and n2 >= 1

    c_star = [("c", i) for i in range(d2)]
    v1 = [("v1", i) for i in range(n1)]
    v2 = [("v2", i) for i in range(n2)]
    u1_d = frozenset((x,) for x in v1)
    u2_d = frozenset((x,) for x in (v2 + c_star))
    p2_d = frozenset((x,) for x in v2)
    b_d = frozenset(((1,),))
    f1_d = set()
    for a, b in e1:
        f1_d.add((("v1", a), ("v1", b)))
        f1_d.add((("v1", b), ("v1", a)))
    f2_d = set()
    for a, b in e2:
        f2_d.add((("v2", a), ("v2", b)))
        f2_d.add((("v2", b), ("v2", a)))
    for i in range(d2):
        for j in range(d2):
            if i != j:
                f2_d.add((c_star[i], c_star[j]))
    db = {
        "U1": u1_d,
        "U2+": u2_d,
        "P2": p2_d,
        "B": b_d,
        "F1": frozenset(f1_d),
        "F2+": frozenset(f2_d),
    }

    par = {"R": None, "N": "R"}
    r_atoms = [("U1", (("v", "x" + str(i)),)) for i in range(1, d1 + 1)]
    r_atoms += [("U2+", (("v", "y" + str(j)),)) for j in range(1, d2 + 1)]
    atoms = {"R": tuple(r_atoms), "N": (("P2", (("v", "y1"),)), ("B", (("v", "w"),)))}
    free_v = {"w"}
    mu = {}
    for i in range(1, d1 + 1):
        for j in range(i + 1, d1 + 1):
            nid = "A1_%d_%d" % (i, j)
            zv = "z1_%d_%d" % (i, j)
            par[nid] = "R"
            atoms[nid] = (
                ("F1", (("v", "x" + str(i)), ("v", "x" + str(j)))),
                ("B", (("v", zv),)),
            )
            free_v.add(zv)
            mu[zv] = 1
    for i in range(1, d2 + 1):
        for j in range(i + 1, d2 + 1):
            nid = "A2_%d_%d" % (i, j)
            zv = "z2_%d_%d" % (i, j)
            par[nid] = "R"
            atoms[nid] = (
                ("F2+", (("v", "y" + str(i)), ("v", "y" + str(j)))),
                ("B", (("v", zv),)),
            )
            free_v.add(zv)
            mu[zv] = 1
    return (("R", par, atoms, frozenset(free_v)), db, mu)


# =============================================================================
# Suites
# =============================================================================


def suite1_membership_reduction():
    cases = []
    # wdPT 1: arity 3, constants, repeated vars, self-join, free vars {x, y, w}
    p1 = (
        "R",
        {"R": None, "N1": "R", "N2": "R"},
        {
            "R": (("T", (("v", "x"), ("v", "x"), ("c", 7))),),
            "N1": (("R2", (("v", "x"), ("v", "y"))), ("R2", (("v", "y"), ("v", "z")))),
            "N2": (("U", (("v", "x"), ("v", "w"))),),
        },
        frozenset(("x", "y", "w")),
    )
    db1 = {
        "T": frozenset(((1, 1, 7), (2, 2, 7), (1, 3, 7))),
        "R2": frozenset(((1, 2), (2, 3), (3, 1))),
        "U": frozenset(((2, 9),)),
    }
    cases.extend([
        (p1, db1, {"x": 1}),
        (p1, db1, {"x": 2}),
        (p1, db1, {"x": 1, "y": 2}),
        (p1, db1, {"x": 2, "w": 9}),
        (p1, db1, {"x": 2, "y": 3, "w": 9}),
        (p1, db1, {}),
        (p1, db1, {"bad": 1}),  # dom(mu) not subset free_v
        (p1, db1, {"x": 99}),   # constant outside dom(D)
    ])

    # wdPT 2: ground atoms (true & false) + optional chains
    p2 = (
        "R",
        {"R": None, "A": "R", "B": "A", "C": "R"},
        {
            "R": (("G", (("c", 1), ("c", 2))), ("P", (("v", "x"),))),
            "A": (("Q", (("v", "x"), ("v", "y"))),),
            "B": (("S", (("v", "y"),)),),
            "C": (("P", (("v", "z"),)),),
        },
        frozenset(("x", "y", "z")),
    )
    db2_t = {
        "G": frozenset(((1, 2),)),
        "P": frozenset(((10,), (20,))),
        "Q": frozenset(((10, 30),)),
        "S": frozenset(((30,),)),
    }
    db2_f = dict(db2_t, G=frozenset())
    cases.extend([
        (p2, db2_t, {"x": 10}),
        (p2, db2_t, {"x": 10, "y": 30}),
        (p2, db2_t, {"x": 10, "z": 20}),
        (p2, db2_t, {"x": 10, "y": 30, "z": 10}),
        (p2, db2_t, {"x": 20, "z": 20}),
        (p2, db2_t, {}),
        (p2, db2_f, {"x": 10}),
        (p2, db2_f, {}),
    ])

    # wdPT 3: empty-atom root + ground-only child (triggers ground-atom YES short-circuit)
    p3 = (
        "R",
        {"R": None, "L": "R", "M": "R"},
        {
            "R": (),
            "L": (("P", (("v", "x"),)),),
            "M": (("P", (("v", "y"),)), ("G", (("c", 1), ("c", 2)))),
        },
        frozenset(("x", "y")),
    )
    cases.extend([
        (p3, db2_t, {}),
        (p3, db2_t, {"x": 10}),
        (p3, db2_t, {"x": 10, "y": 20}),
        (p3, db2_f, {"x": 10}),
        (p3, db2_f, {"x": 10, "y": 20}),
        (p3, db2_t, {"x": 10, "y": 99}),
    ])

    assert len(cases) >= 20
    yes_cnt = 0
    for idx, (wd, db, mu) in enumerate(cases):
        bf = brute_p_max_eval(wd, db, mu)
        g1, g2 = d_w1_reduction(wd, db, mu)
        ans1 = has_k_clique(*g1)
        ans2 = not has_k_clique(*g2)
        assert (ans1 and ans2) == bf, "Mismatch at case " + str(idx)
        if bf:
            yes_cnt += 1
    assert yes_cnt > 0 and yes_cnt < len(cases)

    # Negative checks for complete join vs disjoint union:
    # (1) K_1 + K_3 = K_4 (disjoint union has no K_4; join has K_4)
    e_k1_k3 = {(1, 2), (2, 3), (1, 3)}
    assert not has_k_clique(4, e_k1_k3, 4)
    assert has_k_clique(4, e_k1_k3 | {(0, 1), (0, 2), (0, 3)}, 4)
    # (2) Concrete wdPT negative control for L_2 (maximality): root R = {P(x)} with two
    #     unsatisfiable leaf children M1, M2 (each E_2-like); mu={x->1} IS maximal in p_m(D),
    #     disjoint union yields (K_2-free -> L_2=YES), whereas complete join falsely finds K_2 (L_2=NO).
    p_nc = (
        "R",
        {"R": None, "M1": "R", "M2": "R"},
        {
            "R": (("P", (("v", "x"),)),),
            "M1": (("A", (("v", "a"),)), ("B", (("v", "a"),))),
            "M2": (("C", (("v", "b"),)), ("D", (("v", "b"),))),
        },
        frozenset(("x", "a", "b")),
    )
    db_nc = {
        "P": frozenset(((1,),)),
        "A": frozenset(((1,),)),
        "B": frozenset(((2,),)),
        "C": frozenset(((3,),)),
        "D": frozenset(((4,),)),
    }
    assert brute_p_max_eval(p_nc, db_nc, {"x": 1})
    f2_nc = (
        (("P", (("v", "x"),)), ("A", (("v", "a"),)), ("B", (("v", "a"),))),
        (("P", (("v", "x"),)), ("C", (("v", "b"),)), ("D", (("v", "b"),))),
    )
    g_nc_good = disjunction_to_clique(f2_nc, db_nc, {"x": 1}, complete_join_bug=False)
    g_nc_join = disjunction_to_clique(f2_nc, db_nc, {"x": 1}, complete_join_bug=True)
    assert (not has_k_clique(*g_nc_good)) and has_k_clique(*g_nc_join)
    # (3) Direct disjunction reduction without fixed mu: E_2 + E_2 has no K_2, complete join has K_2.
    sub_e2 = (
        (("A", (("v", "a"),)), ("B", (("v", "a"),))),
        (("C", (("v", "b"),)), ("D", (("v", "b"),))),
    )
    db_e2 = {"A": frozenset(((1,),)), "B": frozenset(((2,),)), "C": frozenset(((3,),)), "D": frozenset(((4,),))}
    g_good = disjunction_to_clique(sub_e2, db_e2, {}, complete_join_bug=False)
    g_join = disjunction_to_clique(sub_e2, db_e2, {}, complete_join_bug=True)
    assert (not has_k_clique(*g_good)) and has_k_clique(*g_join)
    print("SUITE1_DW1=PASS cases=%d yes=%d join_bug_caught=OK" % (len(cases), yes_cnt))


def suite2_hardness_reduction():
    # Graphs: K_2, E_2, K_3, C_4, K_1, empty
    e_empty = frozenset()
    e_k2 = frozenset(((0, 1),))
    e_p3 = frozenset(((0, 1), (1, 2)))
    e_k3 = frozenset(((0, 1), (1, 2), (0, 2)))
    e_c4 = frozenset(((0, 1), (1, 2), (2, 3), (3, 0)))

    instances = (
        # (T, T): G1 has K2, G2 has no K2
        (2, e_k2, 2, 2, e_empty, 2, True),
        # (T, F): G1 has K2, G2 has K2
        (2, e_k2, 2, 2, e_k2, 2, False),
        # (F, T): G1 has no K2, G2 has no K2
        (2, e_empty, 2, 2, e_empty, 2, False),
        # (F, F): G1 has no K2, G2 has K2
        (2, e_empty, 2, 2, e_k2, 2, False),
        # Larger (d1=3, d2=2) and (d1=2, d2=3) across all 4 combos + (3, 3) via exact CQ check
        (3, e_k3, 3, 2, e_empty, 2, True),
        (3, e_k3, 3, 2, e_k2, 2, False),
        (2, e_k2, 2, 3, e_p3, 3, True),
        (2, e_k2, 2, 3, e_k3, 3, False),
        (3, e_k3, 3, 3, e_p3, 3, True),
        (3, e_k3, 3, 3, e_k3, 3, False),
        (4, e_c4, 3, 2, e_k2, 2, False),
        # Degenerate and mixed degenerate cases (forced-NO + (K_2,2)/(E_2,2) padding, no oracle)
        (0, e_empty, 0, 2, e_k2, 2, False),
        (0, e_empty, 0, 2, e_empty, 2, True),
        (0, e_empty, 0, 0, e_empty, 1, True),
        (0, e_empty, 0, 0, e_empty, 0, False),
        (0, e_empty, 0, 3, e_p3, 3, True),
        (0, e_empty, 0, 3, e_k3, 3, False),
        (1, e_empty, 1, 2, e_empty, 2, True),
        (1, e_empty, 1, 2, e_k2, 2, False),
        (1, e_empty, 1, 1, e_empty, 1, False),
        (1, e_empty, 1, 3, e_p3, 3, True),
        (1, e_empty, 1, 3, e_k3, 3, False),
        (0, e_empty, 1, 2, e_empty, 2, False),
        (0, e_empty, 2, 0, e_empty, 2, False),
        (2, e_k2, 2, 0, e_empty, 2, True),
        (2, e_empty, 2, 0, e_empty, 2, False),
        (3, e_k3, 3, 0, e_empty, 3, True),
        (3, e_p3, 3, 0, e_empty, 3, False),
    )
    assert len(instances) >= 20
    for idx, (n1, e1, d1, n2, e2, d2, exp) in enumerate(instances):
        assert (has_k_clique(n1, e1, d1) and (not has_k_clique(n2, e2, d2))) == exp
        wd, db, mu = hardness_reduce(n1, e1, d1, n2, e2, d2)
        assert is_well_designed(wd)
        assert is_ltw1(wd)
        assert max_interface(wd) <= 2
        if len(wd[1]) <= 6:
            bf = brute_p_max_eval(wd, db, mu)
            assert bf == exp, "Hardness mismatch at idx " + str(idx)
        else:
            # For (d1=3, d2=3), compute p(D) and p_m(D) directly from Definition 4 by
            # enumerating all root assignments (x_1..x_{d1}, y_1..y_{d2}) in U1^D x U2+^D
            # and collecting the maximal bitmasks of matched leaf children (since B^D={1},
            # free-variable projections nu|_{x_bar} correspond bijectively to child masks).
            _r, par, ats, _fv = wd
            children = sorted(nid for nid in par if nid != "R")
            c_idx = {nid: bi for bi, nid in enumerate(children)}
            u1_vals = sorted(t[0] for t in db["U1"])
            u2_vals = sorted(t[0] for t in db["U2+"])
            f1_set = db["F1"]
            f2_set = db["F2+"]
            p2_set = {t[0] for t in db["P2"]}
            all_masks = set()
            xs_tups = [(a, b, c) for a in u1_vals for b in u1_vals for c in u1_vals]
            ys_tups = [(a, b, c) for a in u2_vals for b in u2_vals for c in u2_vals]
            for xv in xs_tups:
                xmask = 0
                if (xv[0], xv[1]) in f1_set:
                    xmask |= 1 << c_idx["A1_1_2"]
                if (xv[0], xv[2]) in f1_set:
                    xmask |= 1 << c_idx["A1_1_3"]
                if (xv[1], xv[2]) in f1_set:
                    xmask |= 1 << c_idx["A1_2_3"]
                for yv in ys_tups:
                    mask = xmask
                    if (yv[0], yv[1]) in f2_set:
                        mask |= 1 << c_idx["A2_1_2"]
                    if (yv[0], yv[2]) in f2_set:
                        mask |= 1 << c_idx["A2_1_3"]
                    if (yv[1], yv[2]) in f2_set:
                        mask |= 1 << c_idx["A2_2_3"]
                    if yv[0] in p2_set:
                        mask |= 1 << c_idx["N"]
                    all_masks.add(mask)
            # Maximal elements of all_masks under bitmask inclusion equal p_m(D)
            # (since every child introduces a distinct free variable in x_bar).
            max_masks = {m for m in all_masks if not any((m & m2) == m and m2 != m for m2 in all_masks)}
            mu_mask = sum(1 << c_idx[nid] for nid in children if nid != "N")
            assert (mu_mask in max_masks) == exp, "Hardness(3,3) mismatch at idx " + str(idx)
    print("SUITE2_HARD=PASS cases=%d tw1=OK sbi2=OK wd=OK" % len(instances))


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_membership_reduction()
    suite2_hardness_reduction()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
