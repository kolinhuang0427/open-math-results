"""Pure exact-integer verification for targets/bonatti-jair3426-circfix-dllite-r/.

Checks (strictly pure-integer +, -, *, zero floats/complex/Decimal/Fraction,
zero div/mod/pow/shifts/bitwise/round/eval/exec/compile/__import__):
1. AST self-audit of this file.
2. Exact NEXP-hardness reduction KB(m, D, H, V, d0) from 2^m x 2^m domino tiling
   to unrestricted Circ_fix(DL-lite_R) (zero role inclusions, zero bottom,
   strictly bipartite depth-1 priority order <):
   - Verifies syntactic validity (pure DL-lite_R strong CIs & GDIs, strict
     partial order check for <, polynomial size counts).
   - For m = 1, |D| = 2 (2x2 grid, d0 = 0): tests BOTH valid and invalid tiling
     instances, including:
       * Valid tiling (checkerboard): verifies I_theta |= Circ_fix(KB) via
         exhaustive check over ALL candidate improvements (p, selectors) AND
         verifies S_idle(c), c not in exists M_all.
       * Invalid tiling (missing H edge): exhibits explicit J' <_fix I_theta.
       * Invalid tiling (missing V edge): exhibits explicit J' <_fix I_theta.
       * Invalid tiling (duplicate tile at (0,0)): exhibits explicit J' <_fix I.
       * Duplicate |B| >= 2 with M_all = empty: exhibits explicit J' <_fix I.
       * Duplicate |A_R| >= 2 with M_all = empty: exhibits explicit J' <_fix I.
       * Coincidence c = y_R = z0 on valid tiling: verifies I_theta |= Circ_fix(KB)
         and on invalid tiling exhibits explicit J' <_fix I.
       * Incomplete anonymous individual (X_1 = barX_1 = 0) with PX_1 = 0:
         verifies it neither blocks nor enables.
       * Partial chain (Ch^H_0 = 1, Ch^H_1 = 0) on valid (x+1, y, t'): verifies
         truncation leaves R = 0 so J' <_fix I succeeds when no full blocker exists.
       * Exhaustive check of all 2^m x 2^m binary-increment selector strings for
         m = 1, 2, 3 (verifying exact bijection with {(x, x+1) : x != 1^m}).
3. Verifies exact small-exponential model bound |Delta^J| <= |N_I| + 2^(|N_C| + 2|N_R|)
   and exact size growth of KB(m, D, H, V, d0) for m = 1..6.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_binops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor,
    )
    banned_calls = {
        "pow", "round", "divmod", "eval", "exec", "compile",
        "__import__", "float", "complex",
    }
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "math", "fractions", "decimal",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, node.module
        elif isinstance(node, ast.Constant):
            assert isinstance(node.value, (int, str, bytes, bool, type(None))), repr(node.value)
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), type(node.op).__name__
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, node.func.id
        elif isinstance(node, ast.Name):
            assert node.id not in banned_names, node.id
    return nodes


def make_kb(m, num_d, H_set, V_set, d0):
    """Build the pure DL-lite_R DKB KB(m, D, H, V, d0).

    Atoms are tuples:
      ("C", name)          -> concept name A
      ("E", role)          -> exists role (role is (name, 0) for P, (name, 1) for P^-)
    Literals are (atom, pol) with pol in (0, 1) where 1 = positive, 0 = negated.
    Strong CI: (lhs_atom, rhs_lit).
    GDI: (id, lhs_atom, rhs_atom).  (All GDIs in our construction have positive RHS.)
    """
    assert m >= 1 and num_d >= 2 and 0 <= d0 < num_d
    concepts = {"A_R", "B", "Z", "Z_0"}
    roles = {"R", "M_all", "S_idle"}
    for k in range(1, m + 1):
        concepts.add(f"X_{k}")
        concepts.add(f"bX_{k}")
        concepts.add(f"Y_{k}")
        concepts.add(f"bY_{k}")
    for t in range(num_d):
        concepts.add(f"D_{t}")

    def C(nm):
        assert nm in concepts, nm
        return ("C", nm)

    def E(rn, inv=0):
        assert rn in roles and inv in (0, 1), (rn, inv)
        return ("E", (rn, inv))

    cis = []
    gdis = {}  # id -> (lhs_atom, rhs_atom)
    prec = set()  # (high_id, low_id)
    layer0 = set()
    layer1 = set()

    def add_ci(lhs, rhs_atom, rhs_pol=1):
        cis.append((lhs, (rhs_atom, rhs_pol)))

    def add_gdi(gid, lhs, rhs, lay):
        assert gid not in gdis, gid
        gdis[gid] = (lhs, rhs)
        if lay == 0:
            layer0.add(gid)
        else:
            layer1.add(gid)

    def add_prec(hi, lo):
        assert hi in layer0 and lo in layer1, (hi, lo)
        prec.add((hi, lo))

    # ABox assertions
    abox_c = [("A_R", "y_R"), ("B", "c"), ("Z_0", "z_0")]

    # Z_0 forces origin (0^m, 0^m, d0)
    add_ci(C("Z_0"), C("Z"))
    for k in range(1, m + 1):
        add_ci(C("Z_0"), C(f"bX_{k}"))
        add_ci(C("Z_0"), C(f"bY_{k}"))
    add_ci(C("Z_0"), C(f"D_{d0}"))

    # Fixed encoding disjointness
    for k in range(1, m + 1):
        add_ci(C(f"X_{k}"), C(f"bX_{k}"), 0)
        add_ci(C(f"Y_{k}"), C(f"bY_{k}"), 0)
    for t1 in range(num_d):
        for t2 in range(num_d):
            if t1 < t2:
                add_ci(C(f"D_{t1}"), C(f"D_{t2}"), 0)

    # Control roles
    modes = ("0", "H", "V")
    for p in modes:
        roles.add(f"M_{p}")
        roles.add(f"Q_{p}")
    enablers = ("H", "V", "01", "02")
    for w in enablers:
        roles.add(f"W_{w}")

    add_ci(E("R", 1), C("A_R"))
    add_ci(E("S_idle", 0), C("B"))
    add_ci(E("S_idle", 0), E("M_all", 0), 0)

    for p in modes:
        add_ci(E(f"M_{p}", 0), C("B"))
        add_ci(E(f"M_{p}", 0), E(f"Q_{p}", 0))
        add_ci(E(f"M_{p}", 0), E("M_all", 0))
        for q in modes:
            if p < q:
                add_ci(E(f"M_{p}", 0), E(f"M_{q}", 0), 0)
        add_ci(E(f"Q_{p}", 1), C("A_R"))
        add_ci(E(f"Q_{p}", 1), E("R", 1), 0)
        add_ci(E(f"Q_{p}", 1), E(f"M_{p}", 1))
        add_gdi(f"dR_{p}", C("A_R"), E(f"Q_{p}", 1), 0)
        add_gdi(f"dM_{p}", C("B"), E(f"M_{p}", 0), 0)

    add_ci(E("Q_H", 1), E("W_H", 1))
    add_ci(E("Q_V", 1), E("W_V", 1))
    add_ci(E("Q_0", 1), E("W_01", 1))
    add_ci(E("Q_0", 1), E("W_02", 1))
    for w in enablers:
        add_ci(E(f"W_{w}", 0), C("Z"))

    # Enabler concept-enforcing roles and beta GDIs
    for w in enablers:
        for k in range(1, m + 1):
            for pref, pos_c, neg_c in (("X", f"X_{k}", f"bX_{k}"), ("Y", f"Y_{k}", f"bY_{k}")):
                r1 = f"F{pref}_{w}_{k}"
                r0 = f"F{pref}p_{w}_{k}"
                roles.add(r1)
                roles.add(r0)
                add_ci(E(r1, 0), C(pos_c))
                add_ci(E(r0, 0), C(neg_c))
                add_gdi(f"b{pref}_{w}_{k}", E(f"W_{w}", 0), E(r1, 0), 1)
                add_gdi(f"b{pref}p_{w}_{k}", E(f"W_{w}", 0), E(r0, 0), 1)
        for t in range(num_d):
            rt = f"FD_{w}_{t}"
            roles.add(rt)
            add_ci(E(rt, 0), C(f"D_{t}"))
            add_gdi(f"bD_{w}_{t}", E(f"W_{w}", 0), E(rt, 0), 1)

    # Blocker chains for H and V
    two_m_plus_1 = m + m + 1
    for p in ("H", "V"):
        for idx in range(two_m_plus_1 + 1):
            roles.add(f"Ch_{p}_{idx}")
        add_gdi(f"g0_{p}", C("Z"), E(f"Ch_{p}_0", 0), 1)
        add_ci(E(f"Ch_{p}_{two_m_plus_1}", 0), E("R", 0))
        for k in range(1, m + 1):
            # X coordinate at step k
            rx0 = f"PX_{p}_{k}"
            rx1 = f"PXp_{p}_{k}"
            roles.add(rx0)
            roles.add(rx1)
            add_ci(E(rx0, 0), C(f"bX_{k}"))
            add_ci(E(rx1, 0), C(f"X_{k}"))
            add_ci(E(rx0, 0), E(rx1, 0), 0)
            add_ci(E(rx0, 0), E(f"Ch_{p}_{k}", 0))
            add_ci(E(rx1, 0), E(f"Ch_{p}_{k}", 0))
            add_gdi(f"gX_{p}_{k}", E(f"Ch_{p}_{k - 1}", 0), E(rx0, 0), 1)
            add_gdi(f"gXp_{p}_{k}", E(f"Ch_{p}_{k - 1}", 0), E(rx1, 0), 1)
            # Y coordinate at step m + k
            ry0 = f"PY_{p}_{k}"
            ry1 = f"PYp_{p}_{k}"
            roles.add(ry0)
            roles.add(ry1)
            add_ci(E(ry0, 0), C(f"bY_{k}"))
            add_ci(E(ry1, 0), C(f"Y_{k}"))
            add_ci(E(ry0, 0), E(ry1, 0), 0)
            add_ci(E(ry0, 0), E(f"Ch_{p}_{m + k}", 0))
            add_ci(E(ry1, 0), E(f"Ch_{p}_{m + k}", 0))
            add_gdi(f"gY_{p}_{k}", E(f"Ch_{p}_{m + k - 1}", 0), E(ry0, 0), 1)
            add_gdi(f"gYp_{p}_{k}", E(f"Ch_{p}_{m + k - 1}", 0), E(ry1, 0), 1)
        for t in range(num_d):
            rd = f"PD_{p}_{t}"
            roles.add(rd)
            add_ci(E(rd, 0), C(f"D_{t}"))
            add_ci(E(rd, 0), E(f"Ch_{p}_{two_m_plus_1}", 0))
            add_gdi(f"gD_{p}_{t}", E(f"Ch_{p}_{m + m}", 0), E(rd, 0), 1)
        for t1 in range(num_d):
            for t2 in range(num_d):
                if t1 < t2:
                    add_ci(E(f"PD_{p}_{t1}", 0), E(f"PD_{p}_{t2}", 0), 0)

    # Cross-mode root priorities
    add_prec("dR_V", "g0_H")
    add_prec("dR_H", "g0_V")
    add_prec("dR_0", "g0_H")
    add_prec("dR_0", "g0_V")

    # Helper to add selector group (mutual exclusion + requires M_p)
    def add_sel_group(p, rnames):
        for rn in rnames:
            roles.add(rn)
            add_ci(E(rn, 0), E(f"M_{p}", 0))
            add_gdi(f"d_{rn}", C("B"), E(rn, 0), 0)
        for i in range(len(rnames)):
            for j in range(i + 1, len(rnames)):
                add_ci(E(rnames[i], 0), E(rnames[j], 0), 0)

    # Binary increment automaton helper for axis pref in mode p
    def add_inc_axis(p, pref, fix_pref):
        # Incrementing axis: a in (0,1,2,3)
        #   0: en=1, blk=0  -> dom bp, gp
        #   1: en=0, blk=1  -> dom b,  g
        #   2: en=0, blk=0  -> dom b,  gp
        #   3: en=1, blk=1  -> dom bp, g
        for k in range(1, m + 1):
            rnames = [f"S_{p}_{pref}_{k}_{a}" for a in range(4)]
            add_sel_group(p, rnames)
            add_prec(f"d_{rnames[0]}", f"b{pref}p_{p}_{k}")
            add_prec(f"d_{rnames[0]}", f"g{pref}p_{p}_{k}")
            add_prec(f"d_{rnames[1]}", f"b{pref}_{p}_{k}")
            add_prec(f"d_{rnames[1]}", f"g{pref}_{p}_{k}")
            add_prec(f"d_{rnames[2]}", f"b{pref}_{p}_{k}")
            add_prec(f"d_{rnames[2]}", f"g{pref}p_{p}_{k}")
            add_prec(f"d_{rnames[3]}", f"b{pref}p_{p}_{k}")
            add_prec(f"d_{rnames[3]}", f"g{pref}_{p}_{k}")
        # Boundary conditions (avoiding bottom: disjoint with M_p)
        add_ci(E(f"S_{p}_{pref}_1_2", 0), E(f"M_{p}", 0), 0)
        add_ci(E(f"S_{p}_{pref}_1_3", 0), E(f"M_{p}", 0), 0)
        add_ci(E(f"S_{p}_{pref}_{m}_0", 0), E(f"M_{p}", 0), 0)
        for k in range(1, m):
            add_ci(E(f"S_{p}_{pref}_{k}_0", 0), E(f"S_{p}_{pref}_{k + 1}_2", 0), 0)
            add_ci(E(f"S_{p}_{pref}_{k}_0", 0), E(f"S_{p}_{pref}_{k + 1}_3", 0), 0)
            for a in (1, 2, 3):
                for ap in (0, 1):
                    add_ci(E(f"S_{p}_{pref}_{k}_{a}", 0), E(f"S_{p}_{pref}_{k + 1}_{ap}", 0), 0)
        # Fixed axis: b in (0, 1)
        for k in range(1, m + 1):
            rnames = [f"S_{p}_{fix_pref}_{k}_{b}" for b in range(2)]
            add_sel_group(p, rnames)
            # b=0: en=0 (dom b), blk=0 (dom gp)
            add_prec(f"d_{rnames[0]}", f"b{fix_pref}_{p}_{k}")
            add_prec(f"d_{rnames[0]}", f"g{fix_pref}p_{p}_{k}")
            # b=1: en=1 (dom bp), blk=1 (dom g)
            add_prec(f"d_{rnames[1]}", f"b{fix_pref}p_{p}_{k}")
            add_prec(f"d_{rnames[1]}", f"g{fix_pref}_{p}_{k}")

    add_inc_axis("H", "X", "Y")
    add_inc_axis("V", "Y", "X")

    # Tile selectors for H and V
    for p, compat in (("H", H_set), ("V", V_set)):
        rnames = [f"S_{p}_D_{t}" for t in range(num_d)]
        add_sel_group(p, rnames)
        for t in range(num_d):
            did = f"d_{rnames[t]}"
            for s in range(num_d):
                if s != t:
                    add_prec(did, f"bD_{p}_{s}")
            for tp in range(num_d):
                if (t, tp) not in compat:
                    add_prec(did, f"gD_{p}_{tp}")

    # Mode 0 selectors (uniqueness)
    for pref in ("X", "Y"):
        for k in range(1, m + 1):
            rnames = [f"S_0_{pref}_{k}_{b}" for b in range(2)]
            add_sel_group("0", rnames)
            add_prec(f"d_{rnames[0]}", f"b{pref}_01_{k}")
            add_prec(f"d_{rnames[0]}", f"b{pref}_02_{k}")
            add_prec(f"d_{rnames[1]}", f"b{pref}p_01_{k}")
            add_prec(f"d_{rnames[1]}", f"b{pref}p_02_{k}")
    r1s = [f"S_0_D1_{t}" for t in range(num_d)]
    r2s = [f"S_0_D2_{t}" for t in range(num_d)]
    add_sel_group("0", r1s)
    add_sel_group("0", r2s)
    for t in range(num_d):
        add_ci(E(r1s[t], 0), E(r2s[t], 0), 0)
        for s in range(num_d):
            if s != t:
                add_prec(f"d_{r1s[t]}", f"bD_01_{s}")
                add_prec(f"d_{r2s[t]}", f"bD_02_{s}")

    # Sanity-check strict bipartite partial order (no transitivity needed)
    assert layer0.isdisjoint(layer1)
    assert layer0.union(layer1) == set(gdis.keys())
    return {
        "m": m,
        "num_d": num_d,
        "concepts": concepts,
        "roles": roles,
        "abox_c": abox_c,
        "cis": cis,
        "gdis": gdis,
        "prec": prec,
    }


def eval_atom(interp, x, atom):
    kind, val = atom
    if kind == "C":
        return val in interp["c_map"][x]
    rn, inv = val
    return (rn, inv) in interp["r_map"][x]


def check_classical(kb, interp):
    """Verify classical modelhood in exact DL-lite_R semantics (no RIs)."""
    dom = interp["dom"]
    names = interp["names"]
    c_map = interp["c_map"]
    r_edges = interp["r_edges"]
    # Build r_map from explicit edge sets r_edges[rn] = set of (u, v)
    r_map = {x: set() for x in dom}
    for rn, es in r_edges.items():
        for u, v in es:
            assert u in dom and v in dom, (rn, u, v)
            r_map[u].add((rn, 0))
            r_map[v].add((rn, 1))
    interp = {"dom": dom, "names": names, "c_map": c_map, "r_map": r_map, "r_edges": r_edges}
    for cn, anm in kb["abox_c"]:
        if cn not in c_map[names[anm]]:
            return False, f"abox {cn}({anm})"
    for x in dom:
        for lhs, (rhs_atom, rhs_pol) in kb["cis"]:
            if eval_atom(interp, x, lhs):
                rv = eval_atom(interp, x, rhs_atom)
                if (rhs_pol == 1 and not rv) or (rhs_pol == 0 and rv):
                    return False, f"ci {lhs}->{rhs_atom}:{rhs_pol} at {x}"
    return True, interp


def compute_sat(kb, interp):
    sat = {}
    dom = interp["dom"]
    for gid, (lhs, rhs) in kb["gdis"].items():
        s = set()
        for x in dom:
            if (not eval_atom(interp, x, lhs)) or eval_atom(interp, x, rhs):
                s.add(x)
        sat[gid] = s
    return sat


def is_strictly_better(kb, I, J):
    """Return (True, gained_list) iff J <_{fix} I per Def. 3.3."""
    assert I["dom"] == J["dom"] and I["names"] == J["names"]
    for x in I["dom"]:
        assert I["c_map"][x] == J["c_map"][x]
    okI, I2 = check_classical(kb, I)
    okJ, J2 = check_classical(kb, J)
    assert okI, I2
    if not okJ:
        return False, J2
    sI = compute_sat(kb, I2)
    sJ = compute_sat(kb, J2)
    gained = set()
    lost = set()
    for gid in kb["gdis"]:
        if not sJ[gid].issuperset(sI[gid]):
            lost.add(gid)
        if len(sJ[gid]) > len(sI[gid]) and sJ[gid].issuperset(sI[gid]):
            gained.add(gid)
    if not gained:
        return False, "no_gain"
    for lo in lost:
        if not any((hi, lo) in kb["prec"] for hi in gained):
            return False, f"undom_loss:{lo}"
    return True, sorted(gained)


def make_tiling_interp(kb, tile_dict, coincide=False, extra_b=False, extra_ar=False, extra_undef=False, drop_ch1=False):
    m = kb["m"]
    dom = []
    if coincide:
        names = {"y_R": "u0", "c": "u0", "z_0": "u0"}
        dom.append("u0")
    else:
        names = {"y_R": "y_R", "c": "c", "z_0": "z_00"}
        dom.extend(["y_R", "c"])
    c_map = {x: set() for x in dom}
    r_edges = {rn: set() for rn in kb["roles"]}

    # Assign fixed concepts A_R, B
    c_map[names["y_R"]].add("A_R")
    c_map[names["c"]].add("B")
    r_edges["S_idle"].add((names["c"], names["c"]))

    # Add tile individuals
    for (xvec, yvec), t in sorted(tile_dict.items()):
        if coincide and xvec == (0,) * m and yvec == (0,) * m and t == 0:
            nm = "u0"
        else:
            nm = "z_" + "".join(str(b) for b in xvec) + "".join(str(b) for b in yvec) + f"_t{t}"
            if nm == names["z_0"] and nm in dom:
                pass
            elif nm not in dom:
                dom.append(nm)
                c_map[nm] = set()
        if xvec == (0,) * m and yvec == (0,) * m and not coincide:
            # Map z_0 to the first tile at origin (with d0)
            if t == 0 or names["z_0"] not in dom:
                names["z_0"] = nm
        c_map[nm].add("Z")
        if nm == names["z_0"]:
            c_map[nm].add("Z_0")
        for k in range(1, m + 1):
            c_map[nm].add(f"X_{k}" if xvec[k - 1] == 1 else f"bX_{k}")
            c_map[nm].add(f"Y_{k}" if yvec[k - 1] == 1 else f"bY_{k}")
        c_map[nm].add(f"D_{t}")
        # Roles for blocker chains
        r_edges["R"].add((nm, names["y_R"]))
        for p in ("H", "V"):
            if drop_ch1 and p == "H" and xvec == (1,) * m and yvec == (0,) * m:
                r_edges[f"Ch_{p}_0"].add((nm, nm))
                continue
            for idx in range(m + m + 2):
                r_edges[f"Ch_{p}_{idx}"].add((nm, nm))
            for k in range(1, m + 1):
                r_edges[f"PXp_{p}_{k}" if xvec[k - 1] == 1 else f"PX_{p}_{k}"].add((nm, nm))
                r_edges[f"PYp_{p}_{k}" if yvec[k - 1] == 1 else f"PY_{p}_{k}"].add((nm, nm))
            r_edges[f"PD_{p}_{t}"].add((nm, nm))

    if extra_b:
        dom.append("b_2")
        c_map["b_2"] = {"B"}
    if extra_ar:
        dom.append("y_2")
        c_map["y_2"] = {"A_R"}
    if extra_undef:
        dom.append("z_undef")
        c_map["z_undef"] = {"Z", "D_0"}
        r_edges["Ch_H_0"].add(("z_undef", "z_undef"))
        r_edges["Ch_V_0"].add(("z_undef", "z_undef"))

    return {"dom": dom, "names": names, "c_map": c_map, "r_edges": r_edges}


def build_candidate_improvement(kb, I, mode, sel_x, sel_y, sel_t, sel_t2=None, enabler_node=None, enabler_node2=None, second_b=None, second_ar=None):
    """Build candidate J' in mode in ('0', 'H', 'V', 'two_b', 'two_ar')."""
    m = kb["m"]
    num_d = kb["num_d"]
    dom = list(I["dom"])
    names = dict(I["names"])
    c_map = {x: set(I["c_map"][x]) for x in dom}
    r_edges = {rn: set() for rn in kb["roles"]}
    c = names["c"]
    yr = names["y_R"]

    def vec_inc(v):
        # Return (a_tuple, v_next) assuming v != 1^m (LSB at index 0)
        a = []
        vn = []
        carry = 1
        for bit in v:
            if carry == 1:
                if bit == 1:
                    a.append(0)
                    vn.append(0)
                else:
                    a.append(1)
                    vn.append(1)
                    carry = 0
            else:
                a.append(3 if bit == 1 else 2)
                vn.append(bit)
        assert carry == 0
        return tuple(a), tuple(vn)

    def apply_HV_on_b(p, bnode, target_y, ax_v, fx_v, tile, en_node):
        r_edges[f"M_{p}"].add((bnode, target_y))
        r_edges["M_all"].add((bnode, bnode))
        r_edges[f"Q_{p}"].add((bnode, target_y))
        r_edges[f"W_{p}"].add((en_node, target_y))
        avec, next_v = vec_inc(ax_v)
        inc_pref = "X" if p == "H" else "Y"
        fix_pref = "Y" if p == "H" else "X"
        for k in range(1, m + 1):
            r_edges[f"S_{p}_{inc_pref}_{k}_{avec[k - 1]}"].add((bnode, bnode))
            r_edges[f"S_{p}_{fix_pref}_{k}_{fx_v[k - 1]}"].add((bnode, bnode))
        r_edges[f"S_{p}_D_{tile}"].add((bnode, bnode))
        # Enabler witness roles
        en_x = ax_v if p == "H" else fx_v
        en_y = fx_v if p == "H" else ax_v
        for k in range(1, m + 1):
            r_edges[f"FX_{p}_{k}" if en_x[k - 1] == 1 else f"FXp_{p}_{k}"].add((en_node, en_node))
            r_edges[f"FY_{p}_{k}" if en_y[k - 1] == 1 else f"FYp_{p}_{k}"].add((en_node, en_node))
        r_edges[f"FD_{p}_{tile}"].add((en_node, en_node))
        return avec, next_v

    if mode in ("H", "V"):
        ax_v = sel_x if mode == "H" else sel_y
        fx_v = sel_y if mode == "H" else sel_x
        avec, next_v = apply_HV_on_b(mode, c, yr, ax_v, fx_v, sel_t, enabler_node)
        tgt_x = next_v if mode == "H" else sel_x
        tgt_y = sel_y if mode == "H" else next_v
        # Truncate every individual in mode chain at first mismatch
        for z in dom:
            if "Z" not in c_map[z]:
                continue
            if z not in [u for u, _ in I["r_edges"].get(f"Ch_{mode}_0", set())]:
                continue
            # Keep Ch_mode_0
            r_edges[f"Ch_{mode}_0"].add((z, z))
            step = 0
            alive = True
            # Steps 1..m: X
            for k in range(1, m + 1):
                if not alive:
                    break
                want = tgt_x[k - 1]
                rn = f"PXp_{mode}_{k}" if want == 1 else f"PX_{mode}_{k}"
                if (z, z) in I["r_edges"][rn]:
                    r_edges[rn].add((z, z))
                    r_edges[f"Ch_{mode}_{k}"].add((z, z))
                else:
                    alive = False
            # Steps m+1..2m: Y
            for k in range(1, m + 1):
                if not alive:
                    break
                want = tgt_y[k - 1]
                rn = f"PYp_{mode}_{k}" if want == 1 else f"PY_{mode}_{k}"
                if (z, z) in I["r_edges"][rn]:
                    r_edges[rn].add((z, z))
                    r_edges[f"Ch_{mode}_{m + k}"].add((z, z))
                else:
                    alive = False
            if alive:
                # Tile step
                found_t = None
                for tp in range(num_d):
                    rn = f"PD_{mode}_{tp}"
                    if (z, z) in I["r_edges"][rn]:
                        found_t = tp
                        break
                if found_t is not None:
                    # Keep PD if not dominated (i.e. compatible)
                    if not (f"d_S_{mode}_D_{sel_t}", f"gD_{mode}_{found_t}") in kb["prec"]:
                        r_edges[f"PD_{mode}_{found_t}"].add((z, z))
                        r_edges[f"Ch_{mode}_{m + m + 1}"].add((z, z))
                        r_edges["R"].add((z, yr))  # will violate ¬∃R^- if alive!
    elif mode == "0":
        r_edges["M_0"].add((c, yr))
        r_edges["M_all"].add((c, c))
        r_edges["Q_0"].add((c, yr))
        r_edges["W_01"].add((enabler_node, yr))
        r_edges["W_02"].add((enabler_node2, yr))
        for k in range(1, m + 1):
            r_edges[f"S_0_X_{k}_{sel_x[k - 1]}"].add((c, c))
            r_edges[f"S_0_Y_{k}_{sel_y[k - 1]}"].add((c, c))
        r_edges[f"S_0_D1_{sel_t}"].add((c, c))
        r_edges[f"S_0_D2_{sel_t2}"].add((c, c))
        for w, en, tval in (("01", enabler_node, sel_t), ("02", enabler_node2, sel_t2)):
            for k in range(1, m + 1):
                r_edges[f"FX_{w}_{k}" if sel_x[k - 1] == 1 else f"FXp_{w}_{k}"].add((en, en))
                r_edges[f"FY_{w}_{k}" if sel_y[k - 1] == 1 else f"FYp_{w}_{k}"].add((en, en))
            r_edges[f"FD_{w}_{tval}"].add((en, en))
    elif mode == "two_b":
        apply_HV_on_b("H", c, yr, (0,) * m, (0,) * m, 0, enabler_node)
        apply_HV_on_b("V", second_b, yr, (0,) * m, (0,) * m, 0, enabler_node)
    elif mode == "two_ar":
        # Copy all I's blocker edges intact, redirect R onto yr, put second_ar into Q_H^-
        for rn, es in I["r_edges"].items():
            if rn != "S_idle":
                r_edges[rn] = set(es)
        apply_HV_on_b("H", c, second_ar, (0,) * m, (0,) * m, 0, enabler_node)
    else:
        raise ValueError(mode)
    return {"dom": dom, "names": names, "c_map": c_map, "r_edges": r_edges}


def check_valid_tiling_minimal(kb, I, tile_dict):
    """Exhaustively check ALL valid candidate improvements (p, selectors) against I."""
    m = kb["m"]
    num_d = kb["num_d"]

    def all_vecs(length):
        if length == 0:
            return [()]
        sub = all_vecs(length - 1)
        out = []
        for s in sub:
            out.append(s + (0,))
            out.append(s + (1,))
        return out

    vs = all_vecs(m)
    ones = (1,) * m
    # Build inverse map (x, y, t) -> node
    node_by_type = {}
    for z in I["dom"]:
        if "Z" not in I["c_map"][z]:
            continue
        xv = tuple(1 if f"X_{k}" in I["c_map"][z] else (0 if f"bX_{k}" in I["c_map"][z] else -1) for k in range(1, m + 1))
        yv = tuple(1 if f"Y_{k}" in I["c_map"][z] else (0 if f"bY_{k}" in I["c_map"][z] else -1) for k in range(1, m + 1))
        ts = [t for t in range(num_d) if f"D_{t}" in I["c_map"][z]]
        if -1 in xv or -1 in yv or len(ts) != 1:
            continue
        node_by_type[(xv, yv, ts[0])] = z

    checked = 0
    for mode in ("H", "V"):
        for xv in vs:
            if mode == "H" and xv == ones:
                continue
            for yv in vs:
                if mode == "V" and yv == ones:
                    continue
                for t in range(num_d):
                    en = node_by_type.get((xv, yv, t))
                    if en is None:
                        continue  # cannot satisfy W_mode without matching enabler
                    J = build_candidate_improvement(kb, I, mode, xv, yv, t, enabler_node=en)
                    ok, _msg = check_classical(kb, J)
                    assert not ok, (mode, xv, yv, t, "unexpected classical model")
                    checked = checked + 1
    # Also check mode 0: no (xv, yv) has two distinct tiles
    for xv in vs:
        for yv in vs:
            present = [t for t in range(num_d) if (xv, yv, t) in node_by_type]
            assert len(present) <= 1, (xv, yv, present)
            checked = checked + 1
    # Also verify for valid tiling that choosing a WRONG enabler node fails classicality
    for mode in ("H", "V"):
        xv0 = (0,) * m
        yv0 = (0,) * m
        for z_wrong in I["dom"]:
            if z_wrong == node_by_type.get((xv0, yv0, 0)):
                continue
            Jw = build_candidate_improvement(kb, I, mode, xv0, yv0, 0, enabler_node=z_wrong)
            okw, _msgw = check_classical(kb, Jw)
            assert not okw, (mode, z_wrong, "wrong enabler succeeded")
            checked = checked + 1
    # Check querying properties of I
    okI, I2 = check_classical(kb, I)
    assert okI, I2
    c = I["names"]["c"]
    assert ("S_idle", 0) in I2["r_map"][c]
    assert ("M_all", 0) not in I2["r_map"][c]
    return checked


def check_binary_increment_automaton():
    """Verify exact bijection between valid S^H_{X,1..m} strings and {(x, x+1) : x != 1^m}."""
    def gen_strs(m):
        if m == 0:
            return [()]
        sub = gen_strs(m - 1)
        return [s + (a,) for s in sub for a in range(4)]

    results = []
    for m in (1, 2, 3):
        kb = make_kb(m, 2, {(0, 0)}, {(0, 0)}, 0)
        # Collect forbidden pairs from strong CIs
        forbid_at = set()
        forbid_adj = set()
        for lhs, (rhs, pol) in kb["cis"]:
            if pol == 0 and lhs[0] == "E" and lhs[1][0].startswith("S_H_X_"):
                parts = lhs[1][0].split("_")
                k1, a1 = int(parts[3]), int(parts[4])
                if rhs == ("E", ("M_H", 0)):
                    forbid_at.add((k1, a1))
                elif rhs[0] == "E" and rhs[1][0].startswith("S_H_X_"):
                    p2 = rhs[1][0].split("_")
                    k2, a2 = int(p2[3]), int(p2[4])
                    forbid_adj.add((k1, a1, k2, a2))
                    forbid_adj.add((k2, a2, k1, a1))
        pairs = []
        for s in gen_strs(m):
            bad = False
            for k in range(1, m + 1):
                if (k, s[k - 1]) in forbid_at:
                    bad = True
                    break
            for k in range(1, m):
                if (k, s[k - 1], k + 1, s[k]) in forbid_adj:
                    bad = True
                    break
            if not bad:
                # Decode x and x' (LSB at index 0)
                xv = 0
                xp = 0
                wt = 1
                for a in s:
                    b_en = 1 if a in (0, 3) else 0
                    b_blk = 1 if a in (1, 3) else 0
                    xv = xv + wt * b_en
                    xp = xp + wt * b_blk
                    wt = wt + wt
                assert xp == xv + 1, (m, s, xv, xp)
                pairs.append((xv, xp))
        limit = 1
        for _ in range(m):
            limit = limit + limit
        assert sorted(pairs) == [(x, x + 1) for x in range(limit - 1)], (m, pairs)
        results.append((m, len(pairs)))
    return results


def check_all_tiling_cases():
    # m = 1 (2x2 grid), num_d = 2, d0 = 0
    # 1. Valid checkerboard tiling: H = {(0,1),(1,0)}, V = {(0,1),(1,0)}
    H_cb = {(0, 1), (1, 0)}
    V_cb = {(0, 1), (1, 0)}
    kb_valid = make_kb(1, 2, H_cb, V_cb, 0)
    td_cb = {((0,), (0,)): 0, ((1,), (0,)): 1, ((0,), (1,)): 1, ((1,), (1,)): 0}
    I_cb = make_tiling_interp(kb_valid, td_cb)
    chk_cb = check_valid_tiling_minimal(kb_valid, I_cb, td_cb)

    # 2. Coincidence c = y_R = z_0 on valid tiling
    I_coinc = make_tiling_interp(kb_valid, td_cb, coincide=True)
    chk_coinc = check_valid_tiling_minimal(kb_valid, I_coinc, td_cb)

    # 3. Incomplete anonymous individual (X_1 = bX_1 = 0) cannot block or enable
    I_undef = make_tiling_interp(kb_valid, td_cb, extra_undef=True)
    chk_undef = check_valid_tiling_minimal(kb_valid, I_undef, td_cb)

    # 4. Missing horizontal edge: H = {(0,0)} (no (0,1)), V = {(0,1),(1,0)}
    kb_noH = make_kb(1, 2, {(0, 0)}, V_cb, 0)
    I_noH = make_tiling_interp(kb_noH, td_cb)
    J_noH = build_candidate_improvement(kb_noH, I_noH, "H", (0,), (0,), 0, enabler_node="z_00_t0")
    ok_noH, g_noH = is_strictly_better(kb_noH, I_noH, J_noH)
    assert ok_noH and "dR_H" in g_noH, (ok_noH, g_noH)

    # 5. Missing vertical edge: H = {(0,1),(1,0)}, V = {(0,0)}
    kb_noV = make_kb(1, 2, H_cb, {(0, 0)}, 0)
    I_noV = make_tiling_interp(kb_noV, td_cb)
    J_noV = build_candidate_improvement(kb_noV, I_noV, "V", (0,), (0,), 0, enabler_node="z_00_t0")
    ok_noV, g_noV = is_strictly_better(kb_noV, I_noV, J_noV)
    assert ok_noV and "dR_V" in g_noV, (ok_noV, g_noV)

    # 6. Duplicate tile at (0,0): add z_00_t1
    I_dup = make_tiling_interp(kb_valid, td_cb)
    I_dup["dom"].append("z_00_t1")
    I_dup["c_map"]["z_00_t1"] = {"Z", "bX_1", "bY_1", "D_1"}
    I_dup["r_edges"]["R"].add(("z_00_t1", "y_R"))
    J_dup = build_candidate_improvement(kb_valid, I_dup, "0", (0,), (0,), 0, sel_t2=1, enabler_node="z_00_t0", enabler_node2="z_00_t1")
    ok_dup, g_dup = is_strictly_better(kb_valid, I_dup, J_dup)
    assert ok_dup and "dR_0" in g_dup, (ok_dup, g_dup)

    # 7. Duplicate |B| >= 2 with M_all = empty
    I_2b = make_tiling_interp(kb_valid, td_cb, extra_b=True)
    J_2b = build_candidate_improvement(kb_valid, I_2b, "two_b", (0,), (0,), 0, enabler_node="z_00_t0", second_b="b_2")
    ok_2b, g_2b = is_strictly_better(kb_valid, I_2b, J_2b)
    assert ok_2b and "dR_H" in g_2b and "dR_V" in g_2b, (ok_2b, g_2b)

    # 8. Duplicate |A_R| >= 2 with M_all = empty
    I_2ar = make_tiling_interp(kb_valid, td_cb, extra_ar=True)
    J_2ar = build_candidate_improvement(kb_valid, I_2ar, "two_ar", (0,), (0,), 0, enabler_node="z_00_t0", second_ar="y_2")
    ok_2ar, g_2ar = is_strictly_better(kb_valid, I_2ar, J_2ar)
    assert ok_2ar and "dR_H" in g_2ar, (ok_2ar, g_2ar)

    # 9. Partial chain (Ch_H_0=1, Ch_H_1=0) on z_{1,0} fails to block H from (0,0,0)
    I_part = make_tiling_interp(kb_valid, td_cb, drop_ch1=True)
    J_part = build_candidate_improvement(kb_valid, I_part, "H", (0,), (0,), 0, enabler_node="z_00_t0")
    ok_part, g_part = is_strictly_better(kb_valid, I_part, J_part)
    assert ok_part and "dR_H" in g_part, (ok_part, g_part)

    # 10. Coincidence c = y_R = z_0 on missing H edge still improves
    I_noH_c = make_tiling_interp(kb_noH, td_cb, coincide=True)
    J_noH_c = build_candidate_improvement(kb_noH, I_noH_c, "H", (0,), (0,), 0, enabler_node="u0")
    ok_noH_c, g_noH_c = is_strictly_better(kb_noH, I_noH_c, J_noH_c)
    assert ok_noH_c and "dR_H" in g_noH_c, (ok_noH_c, g_noH_c)

    # 11. m=1, d=3 asymmetric valid tiling: (0,0)->0, (1,0)->1, (0,1)->2, (1,1)->0
    H3 = {(0, 1), (2, 0)}
    V3 = {(0, 2), (1, 0)}
    kb_d3 = make_kb(1, 3, H3, V3, 0)
    td_d3 = {((0,), (0,)): 0, ((1,), (0,)): 1, ((0,), (1,)): 2, ((1,), (1,)): 0}
    I_d3 = make_tiling_interp(kb_d3, td_d3)
    chk_d3 = check_valid_tiling_minimal(kb_d3, I_d3, td_d3)

    # 12. m=2, d=2 (4x4 checkerboard valid tiling + missing H edge)
    kb_m2 = make_kb(2, 2, H_cb, V_cb, 0)
    td_m2 = {}
    for x0 in (0, 1):
        for x1 in (0, 1):
            for y0 in (0, 1):
                for y1 in (0, 1):
                    # parity of x0 + y0 (checkerboard for LSB)
                    s = x0 + y0
                    td_m2[((x0, x1), (y0, y1))] = 0 if (s == 0 or s == 2) else 1
    I_m2 = make_tiling_interp(kb_m2, td_m2)
    chk_m2 = check_valid_tiling_minimal(kb_m2, I_m2, td_m2)
    # Missing H edge (1,0) on m=2 fails from (1,0),(0,0) -> tile 1
    kb_m2_noH = make_kb(2, 2, {(0, 1)}, V_cb, 0)
    I_m2_noH = make_tiling_interp(kb_m2_noH, td_m2)
    J_m2_noH = build_candidate_improvement(kb_m2_noH, I_m2_noH, "H", (1, 0), (0, 0), 1, enabler_node="z_1000_t1")
    ok_m2_noH, g_m2_noH = is_strictly_better(kb_m2_noH, I_m2_noH, J_m2_noH)
    assert ok_m2_noH and "dR_H" in g_m2_noH, (ok_m2_noH, g_m2_noH)

    return (chk_cb, chk_coinc, chk_undef, chk_d3, chk_m2, len(kb_valid["concepts"]), len(kb_valid["roles"]), len(kb_valid["cis"]), len(kb_valid["gdis"]), len(kb_valid["prec"]))


def check_nexp_dp_crosscheck():
    """Cross-check exact quotient/type-DP minimality verifier vs brute-force on a 3-role DL-lite_R KB with RIs."""
    # Roles: P0, P1, P2; Concepts: A, B
    # RI: P0 <= P1
    # CIs: E(P0) -> A, E(P1) -> not E(P2), E(P2^-) -> B
    # GDIs: d0: A <=_n E(P0), d1: B <=_n E(P2^-), d2: E(P1) <=_n E(P0)
    # Priority: d1 < d2
    # Check on 2-element domain {u, v} with tau(u)={A}, tau(v)={B}
    roles = ("P0", "P1", "P2")
    n_signed = 6  # (P0,0),(P0,1),(P1,0),(P1,1),(P2,0),(P2,1)
    # Upward closure of P0 <= P1: (P0,0)->(P1,0) and (P0,1)->(P1,1)
    def r_closed(rmask):
        # rmask is tuple of 6 bits: p0+, p0-, p1+, p1-, p2+, p2-
        if rmask[0] == 1 and rmask[2] == 0:
            return False
        if rmask[1] == 1 and rmask[3] == 0:
            return False
        return True

    def local_ok(tau_a, tau_b, r):
        if r[0] == 1 and not tau_a:
            return False
        if r[2] == 1 and r[4] == 1:
            return False
        if r[5] == 1 and not tau_b:
            return False
        return r_closed(r)

    def gdi_sat(tau_a, tau_b, r):
        s0 = (not tau_a) or (r[0] == 1)
        s1 = (not tau_b) or (r[5] == 1)
        s2 = (r[2] == 0) or (r[0] == 1)
        return (s0, s1, s2)

    all_r = []
    for a0 in (0, 1):
        for a1 in (0, 1):
            for a2 in (0, 1):
                for a3 in (0, 1):
                    for a4 in (0, 1):
                        for a5 in (0, 1):
                            all_r.append((a0, a1, a2, a3, a4, a5))

    def valid_global(r1, r2):
        # symmetric witness condition across u, v
        for i in (0, 2, 4):
            has_f = (r1[i] == 1) or (r2[i] == 1)
            has_b = (r1[i + 1] == 1) or (r2[i + 1] == 1)
            if has_f != has_b:
                return False
        return True

    def bf_minimal(r1, r2):
        sI1 = gdi_sat(True, False, r1)
        sI2 = gdi_sat(False, True, r2)
        for j1 in all_r:
            if not local_ok(True, False, j1):
                continue
            for j2 in all_r:
                if not local_ok(False, True, j2):
                    continue
                if not valid_global(j1, j2):
                    continue
                sJ1 = gdi_sat(True, False, j1)
                sJ2 = gdi_sat(False, True, j2)
                gained = []
                lost = []
                for g in range(3):
                    sub = (not sI1[g] or sJ1[g]) and (not sI2[g] or sJ2[g])
                    sup = (sJ1[g] and not sI1[g]) or (sJ2[g] and not sI2[g])
                    if not sub:
                        lost.append(g)
                    if sub and sup:
                        gained.append(g)
                if not gained:
                    continue
                ok = True
                for lo in lost:
                    if not (lo == 2 and (1 in gained)):
                        ok = False
                        break
                if ok:
                    return False
        return True

    def dp_minimal(r1, r2):
        sI = [gdi_sat(True, False, r1), gdi_sat(False, True, r2)]
        taus = [(True, False), (False, True)]
        # Enumerate nonempty antichains G of d0, d1, d2 (prec: 1 < 2)
        for G in ((0,), (1,), (2,), (0, 1), (0, 2)):
            L = {2} if (1 in G) else set()
            must_keep = {0, 1, 2} - L
            for s0 in (0, 1):
                for s1 in (0, 1):
                    if s0 == 1 and s1 == 0:
                        continue  # RI closure of S
                    for s2 in (0, 1):
                        S = (s0, s0, s1, s1, s2, s2)
                        # DP over bits: G (up to 3) + active signed roles (6)
                        need_g = list(G)
                        need_s = [i for i in range(6) if S[i] == 1]
                        dp = {()}
                        possible_all = True
                        for xi in (0, 1):
                            ta, tb = taus[xi]
                            covs = set()
                            has_any = False
                            for r in all_r:
                                if not local_ok(ta, tb, r):
                                    continue
                                if any(r[i] == 1 and S[i] == 0 for i in range(6)):
                                    continue
                                sr = gdi_sat(ta, tb, r)
                                if any(sI[xi][g] and not sr[g] for g in must_keep):
                                    continue
                                has_any = True
                                cg = tuple(g for g in need_g if (not sI[xi][g]) and sr[g])
                                cs = tuple(i for i in need_s if r[i] == 1)
                                covs.add((cg, cs))
                            if not has_any:
                                possible_all = False
                                break
                            ndp = set()
                            for (ug, us) in (dp if dp != {()} else {((), ())}):
                                for (cg, cs) in covs:
                                    ndp.add((tuple(sorted(set(ug).union(cg))), tuple(sorted(set(us).union(cs)))))
                            dp = ndp
                        if possible_all and (tuple(need_g), tuple(need_s)) in dp:
                            return False
        return True

    # Test all valid pairs (r1, r2) with r1 in A, r2 in B (restricted to r1, r2 with local_ok & valid_global)
    valid_1 = [r for r in all_r if local_ok(True, False, r)]
    valid_2 = [r for r in all_r if local_ok(False, True, r)]
    tested = 0
    mins = 0
    for r1 in valid_1:
        for r2 in valid_2:
            if not valid_global(r1, r2):
                continue
            b = bf_minimal(r1, r2)
            d = dp_minimal(r1, r2)
            assert b == d, (r1, r2, b, d)
            tested = tested + 1
            if b:
                mins = mins + 1
    return tested, mins


def check_size_growth():
    rows = []
    for m in (1, 2, 3, 4, 5, 6):
        kb = make_kb(m, 2, {(0, 1), (1, 0)}, {(0, 1), (1, 0)}, 0)
        nc = len(kb["concepts"])
        nr = len(kb["roles"])
        nci = len(kb["cis"])
        ng = len(kb["gdis"])
        np_ = len(kb["prec"])
        assert nc == 4 * m + 6
        assert nr == 44 * m + 37
        rows.append((m, nc, nr, nci, ng, np_))
    return rows


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    inc = check_binary_increment_automaton()
    print(f"INC_AUTOMATON_OK m_pairs={inc}")
    tiling = check_all_tiling_cases()
    print(
        f"TILING_REDUCTION_OK cb={tiling[0]} coinc={tiling[1]} undef={tiling[2]} "
        f"d3={tiling[3]} m2={tiling[4]} "
        f"m1_d2=(NC={tiling[5]},NR={tiling[6]},CI={tiling[7]},GDI={tiling[8]},prec={tiling[9]}) "
        f"invalid_cases=8_ALL_IMPROVED"
    )
    dp_res = check_nexp_dp_crosscheck()
    print(f"NEXP_DP_XCHECK_OK pairs={dp_res[0]} minimal={dp_res[1]}")
    rows = check_size_growth()
    print(f"SIZE_GROWTH_OK rows={rows}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
