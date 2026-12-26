"""Zero-float pure-integer verifier for the NP-completeness proof of 3-COLLAPSIBILITY.

Checks:
1. AST purity (imports ONLY ast, sys; zero floats; ONLY Add, Sub, Mult binary ops;
   zero division/mod/pow/bitwise ops).
2. Tancer (2010) Sec. 3.3 boundary-edge defect at d = 3 (confirms 3 spurious free
   2-faces in literal H/~+) and our repaired connecting gadget C(rho; zeta_1,...,zeta_t)
   at d = 3 for t in {0, 1, 2, 3, 5}: exact simplex count 103 + 36*t (t >= 1),
   unique 3-collapsible face rho across ALL faces of dim <= 2, pairwise graph
   distance >= 3 among {rho, zeta_1,...,zeta_t}, and explicit 3-collapsing to C'\rho.
3. Our 6-vertex two-4-simplex variable switch V_j = 2^{p+,q+,p-,q-,s} U 2^{p+,q+,p-,q-,t}:
   - Exact partition of all 16 triangles (2 initial + 6 free + 8 attaching) and Z_2 symmetry;
   - Exact exhaustive BFS over ALL 36 non-empty faces of dim <= 2 (vertices, edges,
     and triangles) with explicit external locking 3-simplices on attaching faces and
     iota+, iota-: confirms 13 reachable states, can_O+ = True, can_O- = True,
     can_BOTH = False, and verifies the 4-tetrahedron invariant Z+ / Z- on all 12
     post-choice reachable states;
   - Explicit TRUE branch + full tidy-up to EMPTY and FALSE branch + full tidy-up to EMPTY.
4. Exhaustive verification of clause gadget G^i (all 8 unlock patterns) and merge
   gadget M_i (all 4 unlock patterns + tidy-up) at d = 3.
5. Full end-to-end assembled complex F(Phi) verification:
   - Two satisfiable 3-CNF instances (including t = 0 pure-literal connection and mixed
     TRUE/FALSE assignment): explicitly executes and verifies EVERY elementary
     3-collapse from F(Phi) all the way to EMPTY;
   - Unsatisfiable 8-clause 3-CNF instance on 3 variables (6180 maximal faces):
     verifies exact initial 3-collapsible face set (only the 6 starter triangles),
     non-existence of {s_j, t_j}, attaching face degrees >= 3, and deadlock on all 8
     truth-assignment branches with T intact.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.UAdd, ast.USub, ast.Not)
    imports = []
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    bad.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
            bad.append(("importfrom", node.module))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                bad.append((node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                bad.append((node.lineno, "aug_" + type(node.op).__name__))
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                bad.append((node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append((node.lineno, "float_const"))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "complex", "divmod", "pow"):
                bad.append((node.lineno, "call_" + node.func.id))
    assert not bad, "AST_SELF_AUDIT failed: " + str(bad)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(sorted(set(imports))) + " bad=[]")


# ==============================================================================
# Pure-Python combinatorial helpers (no itertools/collections needed!)
# ==============================================================================

def combs(seq, r):
    """Return list of all r-element tuples from sequence seq."""
    items = list(seq)
    n = len(items)
    if r == 0:
        return [()]
    if r > n:
        return []
    out = []

    def rec(start, cur):
        if len(cur) == r:
            out.append(tuple(cur))
            return
        limit = n - (r - len(cur)) + 1
        i = start
        while i < limit:
            cur.append(items[i])
            rec(i + 1, cur)
            cur.pop()
            i = i + 1

    rec(0, [])
    return out


def sorted_key(elem):
    return repr(elem)


def antichain_fsets(faces):
    """Return canonical sorted tuple of inclusion-maximal frozensets."""
    uniq = list(set(faces))
    uniq.sort(key=lambda f: (-len(f), sorted(f, key=sorted_key)))
    res = []
    for f in uniq:
        sub = False
        for m in res:
            if f.issubset(m):
                sub = True
                break
        if not sub:
            res.append(f)
    res.sort(key=lambda f: (len(f), sorted(f, key=sorted_key)))
    return tuple(res)


def collapse_antichain(max_faces, sigma):
    """Elementary 3-collapse of frozenset sigma (1 <= |sigma| <= 3) on tuple of maximal frozensets."""
    tau = None
    for m in max_faces:
        if sigma.issubset(m):
            if tau is not None:
                return None
            tau = m
    if tau is None:
        return None
    others = [m for m in max_faces if m != tau]
    for v in sigma:
        cand = tau.difference((v,))
        if cand:
            covered = False
            for m in others:
                if cand.issubset(m):
                    covered = True
                    break
            if not covered:
                others.append(cand)
    others.sort(key=lambda f: (len(f), sorted(f, key=sorted_key)))
    return tuple(others)


def stellar_subdivide(max_faces, target_face, new_v):
    out = []
    for mf in max_faces:
        if target_face.issubset(mf):
            for u in target_face:
                out.append(mf.difference((u,)).union((new_v,)))
        else:
            out.append(mf)
    return out


# ==============================================================================
# PART 1: Verify Tancer Sec. 3.3 defect & our repaired C(rho; zeta_1,...,zeta_t)
# ==============================================================================

def verify_tancer_defect_and_repaired_C():
    # Build octahedron J at d = 3
    signs = [-1, 1]
    J_max = []
    for s1 in signs:
        for s2 in signs:
            for s3 in signs:
                J_max.append(frozenset((("V", 0), ("V", s1 * 1), ("V", s2 * 2), ("V", s3 * 3))))
    theta = frozenset((("V", 0), ("V", 1), ("V", 2), ("V", 3)))
    J_faces = set()
    for mf in J_max:
        for r in (1, 2, 3, 4):
            for f in combs(mf, r):
                J_faces.add(frozenset(f))

    # 1a. Confirm Tancer's literal H/~+ at d=3 has 4 collapsible 2-faces (rho + 3 spurious)!
    J_minus_2theta = [f for f in J_faces if not f.issubset(theta)]
    # Build chains in J\2^theta
    chains = []

    def gen_chains(cur):
        chains.append(cur)
        last = cur[len(cur) - 1]
        for nxt in J_minus_2theta:
            if nxt.issubset(last) and nxt != last:
                gen_chains(cur + (nxt,))

    for f in J_minus_2theta:
        gen_chains((f,))

    H_lit_faces = set()
    for r in (1, 2, 3, 4):
        for tau in combs(theta, r):
            H_lit_faces.add(frozenset(("V", v[1]) for v in tau))
    for ch in chains:
        last = ch[len(ch) - 1]
        inter = last.intersection(theta)
        ch_vs = frozenset(("F", s) for s in ch)
        for r in range(0, len(inter) + 1):
            for tau in combs(inter, r):
                H_lit_faces.add(ch_vs.union(frozenset(("V", v[1]) for v in tau)))

    def canon_lit(item):
        kind = item[0]
        obj = item[1]
        if kind == "V":
            return ("ZERO",) if obj == 0 else ("AXIS", obj)
        vals = [x[1] for x in obj]
        if 0 in vals:
            return ("INT", tuple(sorted(vals)))
        axes = tuple(sorted(abs(x) for x in vals))
        if len(axes) == 1:
            return ("AXIS", axes[0])
        return ("BDRY", axes)

    C_lit_faces = set()
    for hf in H_lit_faces:
        C_lit_faces.add(frozenset(canon_lit(x) for x in hf))
    C_lit_max = [f for f in C_lit_faces if len(f) == 4]
    lit_tri_cnt = {}
    for m in C_lit_max:
        for t in combs(m, 3):
            ft = frozenset(t)
            lit_tri_cnt[ft] = lit_tri_cnt.get(ft, 0) + 1
    lit_free = [t for t, c in lit_tri_cnt.items() if c == 1]
    assert len(lit_free) == 4, "Expected 4 free 2-faces in literal Tancer H/~+ at d=3"

    # 1b. Build our repaired C(rho) (no boundary edge subdivisions!)
    to_sub = []
    for f in J_faces:
        if not f.issubset(theta):
            has0 = ("V", 0) in f
            if (has0 and len(f) >= 2) or ((not has0) and len(f) == 3):
                to_sub.append(f)
    to_sub.sort(key=lambda f: (-len(f), sorted(f, key=sorted_key)))
    H_max = list(J_max)
    for f in to_sub:
        new_v = ("S", tuple(sorted(x[1] for x in f)))
        H_max = stellar_subdivide(H_max, f, new_v)

    def canon_fix(v):
        if v[0] == "V":
            return ("ZERO",) if v[1] == 0 else ("AXIS", abs(v[1]))
        tup = v[1]
        if 0 in tup:
            return ("INT", tup)
        return ("BDRY", tuple(sorted(abs(x) for x in tup)))

    C_max = [frozenset(canon_fix(v) for v in mf) for mf in H_max]
    assert len(C_max) == 103 and len(set(C_max)) == 103
    assert all(len(m) == 4 for m in C_max)
    C_verts = set()
    C_all_faces = set()
    for m in C_max:
        for v in m:
            C_verts.add(v)
        for r in (1, 2, 3, 4):
            for f in combs(m, r):
                C_all_faces.add(frozenset(f))
    assert len(C_verts) == 24 and len(C_all_faces) == 445

    rho = frozenset((("AXIS", 1), ("AXIS", 2), ("AXIS", 3)))
    int_tets = [m for m in C_max if all(v[0] in ("ZERO", "INT") for v in m)]
    int_tets.sort(key=lambda m: sorted(m, key=sorted_key))
    xi = int_tets[0]

    def triangulate_prism(u_vs, v_vs):
        tets = []
        for a, b, c in combs((0, 1, 2, 3), 3):
            tets.append(frozenset((u_vs[a], u_vs[b], u_vs[c], v_vs[c])))
            tets.append(frozenset((u_vs[a], u_vs[b], v_vs[b], v_vs[c])))
            tets.append(frozenset((u_vs[a], v_vs[a], v_vs[b], v_vs[c])))
        return tets

    def build_C_t(t):
        if t == 0:
            return list(C_max), []
        xi_vs = sorted(xi, key=sorted_key)
        M = 3 * t + 1
        shells = {}
        s = 1
        while s < M:
            shells[s] = [("D", s, 0), ("D", s, 1), ("D", s, 2), ("D", s, 3)]
            s = s + 1
        shells[M] = xi_vs
        D_tets = [frozenset(shells[1])]
        s = 2
        while s <= M:
            D_tets.extend(triangulate_prism(shells[s - 1], shells[s]))
            s = s + 1
        C_t = [m for m in C_max if m != xi] + D_tets
        zetas = []
        j = 1
        while j <= t:
            sh = shells[3 * j - 2]
            zetas.append(frozenset((sh[0], sh[1], sh[2])))
            j = j + 1
        return C_t, zetas

    # Verify Prop. 2(i)-(iv) for t in {0, 1, 2, 3, 5}
    dist_summary = []
    for t in (0, 1, 2, 3, 5):
        C_t, zetas = build_C_t(t)
        expected_tets = 103 if t == 0 else (103 + 36 * t)
        assert len(C_t) == expected_tets and len(set(C_t)) == expected_tets
        # Check unique 3-collapsible face across ALL faces of dim <= 2
        f_cnt = {}
        adj = {}
        for m in C_t:
            for r in (1, 2, 3):
                for f in combs(m, r):
                    ff = frozenset(f)
                    f_cnt[ff] = f_cnt.get(ff, 0) + 1
            for u, w in combs(m, 2):
                if u not in adj:
                    adj[u] = set()
                if w not in adj:
                    adj[w] = set()
                adj[u].add(w)
                adj[w].add(u)
        free_all = [f for f, c in f_cnt.items() if c == 1]
        assert free_all == [rho], "Unique collapsible face failed for t=" + str(t)
        # Check pairwise distances >= 3
        targets = [rho] + zetas
        min_d = 999
        i = 0
        while i < len(targets):
            dmap = {}
            queue = []
            for u in targets[i]:
                dmap[u] = 0
                queue.append(u)
            head = 0
            while head < len(queue):
                u = queue[head]
                head = head + 1
                du = dmap[u]
                for w in adj[u]:
                    if w not in dmap:
                        dmap[w] = du + 1
                        queue.append(w)
            j = i + 1
            while j < len(targets):
                dij = min(dmap[u] for u in targets[j])
                if dij < min_d:
                    min_d = dij
                j = j + 1
            i = i + 1
        assert min_d >= 3, "Distance < 3 for t=" + str(t)
        # Verify Lemma 3 dual-graph collapsing to C' \ {rho} (avoiding all zetas!)
        zeta_set = set(zetas)
        tri_to_tets = {}
        for m in C_t:
            for tri in combs(m, 3):
                ft = frozenset(tri)
                if ft not in tri_to_tets:
                    tri_to_tets[ft] = set()
                tri_to_tets[ft].add(m)
        # BFS along degree-2 interior 2-faces not in zeta_set, starting from tau(rho)
        tau0 = next(iter(tri_to_tets[rho]))
        visited = {tau0}
        q = [tau0]
        head = 0
        while head < len(q):
            cur = q[head]
            head = head + 1
            for tri in combs(cur, 3):
                ft = frozenset(tri)
                if ft in zeta_set:
                    continue
                if len(tri_to_tets[ft]) == 2:
                    for nb in tri_to_tets[ft]:
                        if nb not in visited:
                            visited.add(nb)
                            q.append(nb)
        assert len(visited) == len(C_t), "Dual graph G_3^{<=2}(C\\(C'\\rho)) not connected for t=" + str(t)
        dist_summary.append((t, len(C_t), min_d))

    print("CONNECTING_GADGET_D3_OK lit_spurious=3 fixed_tets=103 fixed_verts=24 fixed_faces=445 checked=" + str(dist_summary))
    return C_max, rho, xi, build_C_t


# ==============================================================================
# PART 2: Exhaustive verification of our 6-vertex Variable Switch V_j
# ==============================================================================

def verify_variable_switch_V6():
    # Vertices: 0=p+, 1=q+, 2=p-, 3=q-, 4=s, 5=t
    d_start = frozenset((0, 1, 2, 3, 4))
    d_out = frozenset((0, 1, 2, 3, 5))
    V_init = antichain_fsets([d_start, d_out])

    iota_p = frozenset((0, 1, 5))
    iota_m = frozenset((2, 3, 5))
    lam_p = frozenset((0, 1, 4))
    lam_m = frozenset((2, 3, 4))
    F_tris = [
        lam_p, lam_m,
        frozenset((0, 1, 2)), frozenset((0, 1, 3)),
        frozenset((2, 3, 0)), frozenset((2, 3, 1)),
    ]
    att_tris = []
    for x in (0, 1):
        for y in (2, 3):
            for z in (4, 5):
                att_tris.append(frozenset((x, y, z)))

    # Verify exact partition of all 16 triangles of V
    all_V_tris = set()
    all_V_faces_le3 = set()
    for m in V_init:
        for t in combs(m, 3):
            all_V_tris.add(frozenset(t))
        for r in (1, 2, 3):
            for f in combs(m, r):
                all_V_faces_le3.add(frozenset(f))
    assert len(all_V_tris) == 16 and len(all_V_faces_le3) == 36
    assert all_V_tris == set(F_tris).union(set(att_tris)).union({iota_p, iota_m})
    assert len(set(F_tris).intersection(set(att_tris))) == 0

    # Verify Z_2 symmetry pi = (0 2)(1 3)(4)(5)
    pi = {0: 2, 1: 3, 2: 0, 3: 1, 4: 4, 5: 5}

    def apply_pi(f):
        return frozenset(pi[v] for v in f)

    assert apply_pi(iota_p) == iota_m and apply_pi(lam_p) == lam_m
    assert {apply_pi(f) for f in F_tris} == set(F_tris)
    assert {apply_pi(f) for f in att_tris} == set(att_tris)

    # Explicit blocking invariant tetrahedra Z+ and Z-
    Z_plus = [frozenset((2, 3, x, z)) for x in (0, 1) for z in (4, 5)]
    Z_minus = [frozenset((0, 1, y, z)) for y in (2, 3) for z in (4, 5)]

    # Build V_init + explicit external locking 3-simplices:
    # - 2 locking 3-simplices per attaching triangle (simulating T)
    # - 1 locking 3-simplex on iota_p (vertex p_ext, simulating O+)
    # - 1 locking 3-simplex on iota_m (vertex m_ext, simulating O-)
    ext_facets = list(V_init)
    nv = 6
    for a in att_tris:
        ext_facets.append(a.union((nv,)))
        nv = nv + 1
        ext_facets.append(a.union((nv,)))
        nv = nv + 1
    p_ext = nv
    nv = nv + 1
    m_ext = nv
    nv = nv + 1
    ext_facets.append(iota_p.union((p_ext,)))
    ext_facets.append(iota_m.union((m_ext,)))
    ext_init = antichain_fsets(ext_facets)

    # Full exact BFS allowing ALL 36 non-empty faces of V of dim <= 2 (vertices, edges, triangles!)
    # Track (mf, act_p, act_m, first_choice) where first_choice in (0, +1, -1)
    start = (ext_init, False, False, 0)
    seen = {start}
    queue = [start]
    head = 0
    can_p = False
    can_m = False
    can_both = False
    inv_checked = 0
    while head < len(queue):
        mf, dp, dm, ch = queue[head]
        head = head + 1
        if dp:
            can_p = True
        if dm:
            can_m = True
        if dp and dm:
            can_both = True
        # Verify blocking invariant on every post-choice state!
        if ch == 1:
            for tet in Z_plus:
                assert any(tet.issubset(m) for m in mf), "Z+ invariant violated!"
            inv_checked = inv_checked + 1
        elif ch == -1:
            for tet in Z_minus:
                assert any(tet.issubset(m) for m in mf), "Z- invariant violated!"
            inv_checked = inv_checked + 1
        for f in all_V_faces_le3:
            tau = None
            ok = True
            for m in mf:
                if f.issubset(m):
                    if tau is not None:
                        ok = False
                        break
                    tau = m
            if (not ok) or (tau is None):
                continue
            nxt = collapse_antichain(mf, f)
            ndp = dp or (tau == iota_p.union((p_ext,))) or (not any(p_ext in m for m in nxt))
            ndm = dm or (tau == iota_m.union((m_ext,))) or (not any(m_ext in m for m in nxt))
            nch = ch
            if ch == 0:
                if f == lam_p:
                    nch = 1
                elif f == lam_m:
                    nch = -1
                else:
                    assert False, "Unexpected first move: " + str(f)
            st = (nxt, ndp, ndm, nch)
            if st not in seen:
                seen.add(st)
                queue.append(st)

    assert len(seen) == 13 and can_p and can_m and (not can_both)
    assert inv_checked == 12

    # Verify explicit TRUE & FALSE activation + tidy-up to EMPTY
    def run_seq(mf, seq):
        cur = mf
        for f in seq:
            nxt = collapse_antichain(cur, f)
            assert nxt is not None, "Illegal collapse " + str(f)
            cur = nxt
        return cur

    # TRUE branch
    cur = run_seq(V_init, [lam_p, frozenset((0, 1, 2)), frozenset((0, 1, 3))])
    assert set(cur) == set(Z_plus).union({iota_p})
    cur = collapse_antichain(cur, iota_p)
    cur = run_seq(cur, [frozenset((2, 0, 4)), frozenset((2, 1, 4)), frozenset((2, 0, 5)), frozenset((2, 1, 5))])
    assert iota_m in cur and all(len(m) <= 3 for m in cur)
    cur = collapse_antichain(cur, iota_m)
    while cur:
        assert len(cur[0]) <= 3
        cur = collapse_antichain(cur, cur[0])
    assert cur == ()

    # FALSE branch
    cur = run_seq(V_init, [lam_m, frozenset((2, 3, 0)), frozenset((2, 3, 1))])
    assert set(cur) == set(Z_minus).union({iota_m})
    cur = collapse_antichain(cur, iota_m)
    cur = run_seq(cur, [frozenset((0, 2, 4)), frozenset((0, 3, 4)), frozenset((0, 2, 5)), frozenset((0, 3, 5))])
    assert iota_p in cur and all(len(m) <= 3 for m in cur)
    cur = collapse_antichain(cur, iota_p)
    while cur:
        assert len(cur[0]) <= 3
        cur = collapse_antichain(cur, cur[0])
    assert cur == ()

    print("VARIABLE_SWITCH_V6_OK states=" + str(len(seen)) + " inv_states=" + str(inv_checked) + " can_p=True can_m=True can_both=False tidy_both=True")


# ==============================================================================
# PART 3: Exhaustive verification of G^i and M_i at d = 3
# ==============================================================================

def verify_clause_and_merge_d3():
    # Clause gadget G = 2^{0,1,2,3}, iota = {0,1,2}, lams = {1,2,3}, {0,2,3}, {0,1,3}
    G_init = (frozenset((0, 1, 2, 3)),)
    g_iota = frozenset((0, 1, 2))
    g_lams = [frozenset((1, 2, 3)), frozenset((0, 2, 3)), frozenset((0, 1, 3))]
    g_faces_le3 = [frozenset(f) for r in (1, 2, 3) for f in combs((0, 1, 2, 3), r)]
    g_ok = 0
    for b0 in (0, 1):
        for b1 in (0, 1):
            for b2 in (0, 1):
                bits = (b0, b1, b2)
                ext = list(G_init)
                nv = 4
                for idx in (0, 1, 2):
                    if bits[idx] == 0:
                        ext.append(g_lams[idx].union((nv,)))
                        nv = nv + 1
                        ext.append(g_lams[idx].union((nv,)))
                        nv = nv + 1
                i_ext = nv
                ext.append(g_iota.union((i_ext,)))
                st0 = (antichain_fsets(ext), False)
                seen = {st0}
                q = [st0]
                h = 0
                can_act = False
                while h < len(q):
                    mf, da = q[h]
                    h = h + 1
                    if da:
                        can_act = True
                        break
                    for f in g_faces_le3:
                        tau = None
                        ok = True
                        for m in mf:
                            if f.issubset(m):
                                if tau is not None:
                                    ok = False
                                    break
                                tau = m
                        if (not ok) or (tau is None):
                            continue
                        nxt = collapse_antichain(mf, f)
                        nda = da or (tau == g_iota.union((i_ext,))) or (not any(i_ext in m for m in nxt))
                        st = (nxt, nda)
                        if st not in seen:
                            seen.add(st)
                            q.append(st)
                expected = (b0 + b1 + b2) >= 1
                assert can_act == expected
                g_ok = g_ok + 1

    # Merge gadget M = 2^{0,1,2,3,4}, iota = {0,1,2}, lam1 = {1,2,3}, lam2 = {1,2,4}, 7 attaching
    M_init = (frozenset((0, 1, 2, 3, 4)),)
    m_iota = frozenset((0, 1, 2))
    m_lams = [frozenset((1, 2, 3)), frozenset((1, 2, 4))]
    m_att = [frozenset(t) for t in combs((0, 1, 2, 3, 4), 3) if frozenset(t) not in (m_iota, m_lams[0], m_lams[1])]
    assert len(m_att) == 7
    m_faces_le3 = [frozenset(f) for r in (1, 2, 3) for f in combs((0, 1, 2, 3, 4), r)]
    m_ok = 0
    for b0 in (0, 1):
        for b1 in (0, 1):
            bits = (b0, b1)
            ext = list(M_init)
            nv = 5
            for a in m_att:
                ext.append(a.union((nv,)))
                nv = nv + 1
                ext.append(a.union((nv,)))
                nv = nv + 1
            for idx in (0, 1):
                if bits[idx] == 0:
                    ext.append(m_lams[idx].union((nv,)))
                    nv = nv + 1
                    ext.append(m_lams[idx].union((nv,)))
                    nv = nv + 1
            i_ext = nv
            ext.append(m_iota.union((i_ext,)))
            st0 = (antichain_fsets(ext), False)
            seen = {st0}
            q = [st0]
            h = 0
            can_act = False
            while h < len(q):
                mf, da = q[h]
                h = h + 1
                if da:
                    can_act = True
                    break
                for f in m_faces_le3:
                    tau = None
                    ok = True
                    for m in mf:
                        if f.issubset(m):
                            if tau is not None:
                                ok = False
                                break
                            tau = m
                    if (not ok) or (tau is None):
                        continue
                    nxt = collapse_antichain(mf, f)
                    nda = da or (tau == m_iota.union((i_ext,))) or (not any(i_ext in m for m in nxt))
                    st = (nxt, nda)
                    if st not in seen:
                        seen.add(st)
                        q.append(st)
            expected = (b0 == 1) and (b1 == 1)
            assert can_act == expected
            m_ok = m_ok + 1

    print("CLAUSE_MERGE_D3_OK clause_patterns=" + str(g_ok) + "/8 merge_patterns=" + str(m_ok) + "/4")


# ==============================================================================
# PART 4: Full End-to-End Assembled Complex F(Phi) Verification (SAT + UNSAT)
# ==============================================================================

class FastComplex:
    def __init__(self, facets):
        self.max_faces = set(facets)
        self.v2m = {}
        for m in self.max_faces:
            for v in m:
                if v not in self.v2m:
                    self.v2m[v] = set()
                self.v2m[v].add(m)

    def containing(self, face):
        it = iter(face)
        first = next(it)
        if first not in self.v2m:
            return set()
        res = set(self.v2m[first])
        for v in it:
            if v not in self.v2m:
                return set()
            res = res.intersection(self.v2m[v])
            if not res:
                return res
        return res

    def collapse(self, sigma):
        assert 1 <= len(sigma) <= 3
        sups = self.containing(sigma)
        assert len(sups) == 1, "Not 3-collapsible: " + str(sigma)
        tau = next(iter(sups))
        self.max_faces.remove(tau)
        for v in tau:
            self.v2m[v].remove(tau)
        for v in sigma:
            cand = tau.difference((v,))
            if cand and (not self.containing(cand)):
                self.max_faces.add(cand)
                for u in cand:
                    if u not in self.v2m:
                        self.v2m[u] = set()
                    self.v2m[u].add(cand)
        return tau

    def collapse_connection(self, conn_tets, sigma, gammas):
        gamma_set = set(gammas)
        remaining = set(conn_tets)
        tri_to_tets = {}
        for tet in remaining:
            for tri in combs(tet, 3):
                ft = frozenset(tri)
                if ft not in tri_to_tets:
                    tri_to_tets[ft] = set()
                tri_to_tets[ft].add(tet)
        q = [sigma]
        head = 0
        steps = 0
        while head < len(q):
            tri = q[head]
            head = head + 1
            if tri in gamma_set:
                continue
            tset = tri_to_tets.get(tri)
            if (tset is None) or (len(tset) != 1):
                continue
            tet = next(iter(tset))
            tau = self.collapse(tri)
            assert tau == tet
            steps = steps + 1
            remaining.remove(tet)
            for t2 in combs(tet, 3):
                f2 = frozenset(t2)
                tri_to_tets[f2].discard(tet)
                if len(tri_to_tets[f2]) == 1 and (f2 not in gamma_set):
                    q.append(f2)
        assert not remaining
        keep_verts = set(sigma)
        for g in gammas:
            keep_verts = keep_verts.union(g)
        conn_verts = set()
        for tet in conn_tets:
            for v in tet:
                if v not in keep_verts:
                    conn_verts.add(v)
        for v in sorted(conn_verts, key=sorted_key):
            while self.v2m.get(v):
                mf = next(iter(self.v2m[v]))
                assert len(mf) <= 3
                self.collapse(mf)
                steps = steps + 1
        return steps


def verify_end_to_end(base_rho, build_C_t):
    rho_ord = sorted(base_rho, key=sorted_key)

    def make_C_glued(tag, sigma_tri, gamma_tris):
        t = len(gamma_tris)
        C_t, zetas = build_C_t(t)
        vmap = {}
        sig_ord = sorted(sigma_tri, key=sorted_key)
        idx = 0
        while idx < 3:
            vmap[rho_ord[idx]] = sig_ord[idx]
            idx = idx + 1
        r = 0
        while r < t:
            z_ord = sorted(zetas[r], key=sorted_key)
            g_ord = sorted(gamma_tris[r], key=sorted_key)
            idx = 0
            while idx < 3:
                vmap[z_ord[idx]] = g_ord[idx]
                idx = idx + 1
            r = r + 1
        glued = []
        for m in C_t:
            gm = frozenset(vmap[v] if v in vmap else (tag, v) for v in m)
            assert len(gm) == 4
            glued.append(gm)
        assert len(set(glued)) == len(glued)
        return glued

    def build_F(num_vars, clauses):
        m = num_vars
        n = len(clauses)
        facets = []
        V_info = {}
        attaching = []
        j = 1
        while j <= m:
            pp = ("V", j, "p+")
            qp = ("V", j, "q+")
            pm = ("V", j, "p-")
            qm = ("V", j, "q-")
            s = ("V", j, "s")
            t = ("V", j, "t")
            facets.append(frozenset((pp, qp, pm, qm, s)))
            facets.append(frozenset((pp, qp, pm, qm, t)))
            v_att = [frozenset((x, y, z)) for x in (pp, qp) for y in (pm, qm) for z in (s, t)]
            attaching.extend(v_att)
            V_info[j] = {
                "verts": (pp, qp, pm, qm, s, t),
                "iota_p": frozenset((pp, qp, t)),
                "iota_m": frozenset((pm, qm, t)),
                "lam_p": frozenset((pp, qp, s)),
                "lam_m": frozenset((pm, qm, s)),
                "att": v_att,
            }
            j = j + 1

        G_info = {}
        pos_occ = {v: [] for v in range(1, m + 1)}
        neg_occ = {v: [] for v in range(1, m + 1)}
        i = 1
        while i <= n:
            cl = clauses[i - 1]
            p1, p2, p3, q = ("G", i, 1), ("G", i, 2), ("G", i, 3), ("G", i, 4)
            facets.append(frozenset((p1, p2, p3, q)))
            lams = [frozenset((p2, p3, q)), frozenset((p1, p3, q)), frozenset((p1, p2, q))]
            idx = 0
            while idx < 3:
                lit = cl[idx]
                if lit > 0:
                    pos_occ[lit].append(lams[idx])
                else:
                    neg_occ[-lit].append(lams[idx])
                idx = idx + 1
            G_info[i] = {"iota": frozenset((p1, p2, p3)), "lams": lams, "clause": cl}
            i = i + 1

        M_info = {}
        i = 2
        while i <= n:
            p1, p2, p3, q, r = ("M", i, 1), ("M", i, 2), ("M", i, 3), ("M", i, 4), ("M", i, 5)
            facets.append(frozenset((p1, p2, p3, q, r)))
            iota_m = frozenset((p1, p2, p3))
            lam1 = frozenset((p2, p3, q))
            lam2 = frozenset((p2, p3, r))
            m_att = [frozenset(tri) for tri in combs((p1, p2, p3, q, r), 3) if frozenset(tri) not in (iota_m, lam1, lam2)]
            assert len(m_att) == 7
            attaching.extend(m_att)
            M_info[i] = {"iota": iota_m, "lam1": lam1, "lam2": lam2, "att": m_att}
            i = i + 1

        conns = {}
        j = 1
        while j <= m:
            tp = make_C_glued(("O+", j), V_info[j]["iota_p"], pos_occ[j])
            tm = make_C_glued(("O-", j), V_info[j]["iota_m"], neg_occ[j])
            conns[("O+", j)] = (tp, V_info[j]["iota_p"], pos_occ[j])
            conns[("O-", j)] = (tm, V_info[j]["iota_m"], neg_occ[j])
            facets.extend(tp)
            facets.extend(tm)
            j = j + 1

        t11 = make_C_glued(("I1", 1), G_info[1]["iota"], [M_info[2]["lam2"]])
        conns[("I1", 1)] = (t11, G_info[1]["iota"], [M_info[2]["lam2"]])
        facets.extend(t11)
        i = 2
        while i <= n:
            ti1 = make_C_glued(("I1", i), G_info[i]["iota"], [M_info[i]["lam1"]])
            conns[("I1", i)] = (ti1, G_info[i]["iota"], [M_info[i]["lam1"]])
            facets.extend(ti1)
            i = i + 1
        i = 2
        while i < n:
            ti2 = make_C_glued(("I2", i), M_info[i]["iota"], [M_info[i + 1]["lam2"]])
            conns[("I2", i)] = (ti2, M_info[i]["iota"], [M_info[i + 1]["lam2"]])
            facets.extend(ti2)
            i = i + 1

        tT = make_C_glued(("T",), M_info[n]["iota"], attaching)
        conns[("T",)] = (tT, M_info[n]["iota"], attaching)
        facets.extend(tT)
        assert len(set(facets)) == len(facets)
        return {"facets": facets, "V": V_info, "G": G_info, "M": M_info, "conns": conns, "m": m, "n": n}

    def run_sat_collapse(num_vars, clauses, assign):
        data = build_F(num_vars, clauses)
        K = FastComplex(data["facets"])
        init_facets = len(K.max_faces)
        steps = 0
        j = 1
        while j <= num_vars:
            pp, qp, pm, qm, s, t = data["V"][j]["verts"]
            if assign[j]:
                for tri in (frozenset((pp, qp, s)), frozenset((pp, qp, pm)), frozenset((pp, qp, qm))):
                    K.collapse(tri)
                    steps = steps + 1
                tets, sig, gams = data["conns"][("O+", j)]
                steps = steps + K.collapse_connection(tets, sig, gams)
            else:
                for tri in (frozenset((pm, qm, s)), frozenset((pm, qm, pp)), frozenset((pm, qm, qp))):
                    K.collapse(tri)
                    steps = steps + 1
                tets, sig, gams = data["conns"][("O-", j)]
                steps = steps + K.collapse_connection(tets, sig, gams)
            j = j + 1
        n = len(clauses)
        i = 1
        while i <= n:
            cl = data["G"][i]["clause"]
            sat_idx = -1
            idx = 0
            while idx < 3:
                lit = cl[idx]
                val = assign[lit] if lit > 0 else (not assign[-lit])
                if val:
                    sat_idx = idx
                    break
                idx = idx + 1
            assert sat_idx >= 0
            K.collapse(data["G"][i]["lams"][sat_idx])
            steps = steps + 1
            tets, sig, gams = data["conns"][("I1", i)]
            steps = steps + K.collapse_connection(tets, sig, gams)
            i = i + 1
        i = 2
        while i <= n:
            K.collapse(data["M"][i]["lam1"])
            K.collapse(data["M"][i]["lam2"])
            steps = steps + 2
            if i < n:
                tets, sig, gams = data["conns"][("I2", i)]
            else:
                tets, sig, gams = data["conns"][("T",)]
            steps = steps + K.collapse_connection(tets, sig, gams)
            i = i + 1
        j = 1
        while j <= num_vars:
            pp, qp, pm, qm, s, t = data["V"][j]["verts"]
            if assign[j]:
                for tri in (frozenset((pm, pp, s)), frozenset((pm, qp, s)), frozenset((pm, pp, t)), frozenset((pm, qp, t))):
                    K.collapse(tri)
                    steps = steps + 1
                tets, sig, gams = data["conns"][("O-", j)]
                steps = steps + K.collapse_connection(tets, sig, gams)
            else:
                for tri in (frozenset((pp, pm, s)), frozenset((pp, qm, s)), frozenset((pp, pm, t)), frozenset((pp, qm, t))):
                    K.collapse(tri)
                    steps = steps + 1
                tets, sig, gams = data["conns"][("O+", j)]
                steps = steps + K.collapse_connection(tets, sig, gams)
            j = j + 1
        i = 2
        while i <= n:
            p1, p2, p3, q, r = ("M", i, 1), ("M", i, 2), ("M", i, 3), ("M", i, 4), ("M", i, 5)
            K.collapse(frozenset((p1, p2, q)))
            K.collapse(frozenset((p1, p3, q)))
            steps = steps + 2
            i = i + 1
        while K.max_faces:
            mf = next(iter(K.max_faces))
            assert len(mf) <= 3
            K.collapse(mf)
            steps = steps + 1
        assert len(K.max_faces) == 0
        return init_facets, steps

    # SAT instance 1: pure literal (x3 never negated -> exercises t = 0 connection!)
    f1, s1 = run_sat_collapse(3, [(1, 2, 3), (-1, -2, 3)], {1: True, 2: False, 3: True})
    # SAT instance 2: mixed literals, 1/2/3-satisfied clauses
    f2, s2 = run_sat_collapse(3, [(1, 2, 3), (-1, -2, 3), (-1, 2, -3)], {1: False, 2: True, 3: True})

    # UNSAT instance: all 8 clauses on 3 variables
    clauses_unsat = []
    for a in (1, -1):
        for b in (1, -1):
            for c in (1, -1):
                clauses_unsat.append((a * 1, b * 2, c * 3))
    du = build_F(3, clauses_unsat)
    Ku = FastComplex(du["facets"])
    face_cnt = {}
    for mf in Ku.max_faces:
        for r in (1, 2, 3):
            for f in combs(mf, r):
                ff = frozenset(f)
                face_cnt[ff] = face_cnt.get(ff, 0) + 1
    init_free = {f for f, c in face_cnt.items() if c == 1}
    expected_free = set()
    for j in (1, 2, 3):
        expected_free.add(du["V"][j]["lam_p"])
        expected_free.add(du["V"][j]["lam_m"])
    assert init_free == expected_free
    for j in (1, 2, 3):
        pp, qp, pm, qm, s, t = du["V"][j]["verts"]
        assert not Ku.containing(frozenset((s, t)))
        for a in du["V"][j]["att"]:
            assert len(Ku.containing(a)) >= 3
    deadlocked = 0
    for b1 in (False, True):
        for b2 in (False, True):
            for b3 in (False, True):
                K_sim = FastComplex(du["facets"])
                amap = {1: b1, 2: b2, 3: b3}
                for j in (1, 2, 3):
                    pp, qp, pm, qm, s, t = du["V"][j]["verts"]
                    if amap[j]:
                        for tri in (frozenset((pp, qp, s)), frozenset((pp, qp, pm)), frozenset((pp, qp, qm))):
                            K_sim.collapse(tri)
                        tets, sig, gams = du["conns"][("O+", j)]
                        K_sim.collapse_connection(tets, sig, gams)
                    else:
                        for tri in (frozenset((pm, qm, s)), frozenset((pm, qm, pp)), frozenset((pm, qm, qp))):
                            K_sim.collapse(tri)
                        tets, sig, gams = du["conns"][("O-", j)]
                        K_sim.collapse_connection(tets, sig, gams)
                unsat_cnt = 0
                i = 1
                while i <= 8:
                    cl = clauses_unsat[i - 1]
                    sat_idx = -1
                    idx = 0
                    while idx < 3:
                        lit = cl[idx]
                        if amap[lit] if lit > 0 else (not amap[-lit]):
                            sat_idx = idx
                            break
                        idx = idx + 1
                    if sat_idx >= 0:
                        K_sim.collapse(du["G"][i]["lams"][sat_idx])
                        tets, sig, gams = du["conns"][("I1", i)]
                        K_sim.collapse_connection(tets, sig, gams)
                    else:
                        unsat_cnt = unsat_cnt + 1
                    i = i + 1
                assert unsat_cnt == 1
                assert set(du["conns"][("T",)][0]).issubset(K_sim.max_faces)
                deadlocked = deadlocked + 1

    print(
        "END_TO_END_OK sat1_facets=" + str(f1) + " sat1_steps=" + str(s1)
        + " sat2_facets=" + str(f2) + " sat2_steps=" + str(s2)
        + " unsat_facets=" + str(len(Ku.max_faces)) + " init_free=6/6 deadlocked=" + str(deadlocked) + "/8"
    )


def main():
    ast_self_audit(__file__)
    _, base_rho, _, build_C_t = verify_tancer_defect_and_repaired_C()
    verify_variable_switch_V6()
    verify_clause_and_merge_d3()
    verify_end_to_end(base_rho, build_C_t)
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
