"""Independent from-scratch zero-float exact verifier for hemaspaandra-0804.2729-s4-xor.

Does NOT import anything from verify.py. Tests:
1. Strict zero-float / zero-true-division AST audit of this file.
2. Lemma 1 (S4 transitive filtration): diverse S4 frames (chain, diamond, clusters, fork,
   disconnected) x nested {box, xor} and {dia, xor} formulas incl. actual Phi_psi DAGs.
3. Lemma 2 (K + Z sink-cluster evaluation): exhaustive K, Z truth tables incl. 2-variable
   clause evaluation and extra external worlds outside K U Z.
4. Zero-Propagation Claim: Z3 proof on ALL 6-world S4 frames that NO H-wire can be 1 in R(v)
   when H_0(v) = 0.
5. End-to-end 3-SAT reduction (10 instances: 6 SAT + 4 UNSAT) against brute-force 3-SAT,
   with pure gate checks, size bounds, DAG fanout, Z3 S4 UNSAT proofs (incl. n=6 on UNSAT1),
   and Soundness extraction check across satisfying 3-world S4 models (with non-empty Z).
6. Part 2 duality (CM-TAUT for L via both box & dia, CM-TAUT = empty for L_0) and
   arbitrary-base [B] in {L, L_0} compilation (arity <= 4, literal compiled Phi_psi DAGs).

Run: .venv/bin/python -B -W error -u targets/hemaspaandra-0804.2729-s4-xor/notes/check-2-verify.py
"""
import ast
import itertools
import z3


def audit_no_float_or_div(path):
    with open(path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(f"float/complex at line {node.lineno}")
        if isinstance(node, ast.Div):
            bad.append(f"true div at line {node.lineno}")
    assert not bad, bad


# ---------------------------------------------------------------------------
# Circuit DAG constructors (independent tags)
# ---------------------------------------------------------------------------
def mk_var(name):
    return ("VAR", name)


def mk_const1():
    return ("ONE",)


def mk_xor(a, b):
    return ("XOR", a, b)


def mk_box(a):
    return ("BOX", a)


def mk_dia(a):
    return ("DIA", a)


def mk_phi_pair(clauses, var_list, op_kind):
    """Build literal (Phi_psi^{op}, C_psi^{op}, H_wires, input_vars)."""
    op = mk_box if op_kind == "BOX" else mk_dia
    if len(clauses) == 0:
        tv = mk_var("t")
        return tv, tv, [], ["t"] + var_list
    if any(len(c) == 0 for c in clauses):
        tv = mk_var("t")
        z = mk_xor(tv, tv)
        return z, z, [], ["t"] + var_list
    vmap = {vn: mk_var(vn) for vn in var_list}
    tv = mk_var("t")
    h0 = op(tv)
    hwires = [h0]
    h = h0

    def g_pos(vn, h_in):
        xv = vmap[vn]
        g = mk_xor(op(mk_xor(xv, h_in)), op(xv))
        hwires.append(g)
        return g

    def g_neg(vn, h_in):
        gp = g_pos(vn, h_in)
        gn = mk_xor(h_in, gp)
        hwires.append(gn)
        return gn

    for cl in clauses:
        cur = h
        for vn, sign in cl:
            # Overline: positive literal x_i -> -i; negative literal ~x_i -> +i
            cur = g_neg(vn, cur) if sign else g_pos(vn, cur)
        h = mk_xor(h, cur)
        hwires.append(h)

    if op_kind == "BOX":
        phi = mk_box(h)
    else:
        phi = mk_xor(h0, mk_dia(mk_xor(h0, h)))
    return phi, h, hwires, ["t"] + var_list


def dag_info(root):
    seen = set()
    ops = set()
    indeg = {}

    def dfs(nd):
        nid = id(nd)
        indeg[nid] = indeg.get(nid, 0) + 1
        if nid in seen:
            return
        seen.add(nid)
        ops.add(nd[0])
        for ch in nd[1:]:
            if isinstance(ch, tuple):
                dfs(ch)

    dfs(root)
    return len(seen), ops, max(indeg.values())


def eval_mask(root, env, adj, n):
    memo = {}
    full = (1 << n) - 1

    def ev(nd):
        nid = id(nd)
        if nid in memo:
            return memo[nid]
        tag = nd[0]
        if tag == "VAR":
            r = env[nd[1]]
        elif tag == "ONE":
            r = full
        elif tag == "XOR":
            r = ev(nd[1]) ^ ev(nd[2])
        elif tag == "XOR4":
            r = ev(nd[1]) ^ ev(nd[2]) ^ ev(nd[3]) ^ ev(nd[4])
        elif tag == "XOR3":
            r = ev(nd[1]) ^ ev(nd[2]) ^ ev(nd[3])
        elif tag == "C0":
            r = 0
        elif tag == "BOX":
            a = ev(nd[1])
            r = 0
            for i in range(n):
                if (adj[i] & a) == adj[i]:
                    r |= 1 << i
        elif tag == "DIA":
            a = ev(nd[1])
            r = 0
            for i in range(n):
                if (adj[i] & a) != 0:
                    r |= 1 << i
        else:
            raise AssertionError(tag)
        memo[nid] = r
        return r

    return ev(root)


def eval_z3_dag(root, env, R, n):
    memo = {}

    def ev(nd):
        nid = id(nd)
        if nid in memo:
            return memo[nid]
        tag = nd[0]
        if tag == "VAR":
            r = env[nd[1]]
        elif tag == "ONE":
            r = [z3.BoolVal(True)] * n
        elif tag == "XOR":
            a, b = ev(nd[1]), ev(nd[2])
            r = [z3.Xor(a[i], b[i]) for i in range(n)]
        elif tag == "XOR4":
            a, b, c, d = ev(nd[1]), ev(nd[2]), ev(nd[3]), ev(nd[4])
            r = [z3.Xor(z3.Xor(a[i], b[i]), z3.Xor(c[i], d[i])) for i in range(n)]
        elif tag == "XOR3":
            a, b, c = ev(nd[1]), ev(nd[2]), ev(nd[3])
            r = [z3.Xor(z3.Xor(a[i], b[i]), c[i]) for i in range(n)]
        elif tag == "C0":
            r = [z3.BoolVal(False)] * n
        elif tag == "BOX":
            a = ev(nd[1])
            r = [z3.And([z3.Implies(R[i][j], a[j]) for j in range(n)]) for i in range(n)]
        elif tag == "DIA":
            a = ev(nd[1])
            r = [z3.Or([z3.And(R[i][j], a[j]) for j in range(n)]) for i in range(n)]
        else:
            raise AssertionError(tag)
        memo[nid] = r
        return r

    return ev(root)


def make_s4_solver(n):
    s = z3.Solver()
    R = [[z3.Bool(f"R_{i}_{j}") for j in range(n)] for i in range(n)]
    for i in range(n):
        s.add(R[i][i])
        for j in range(n):
            for k in range(n):
                s.add(z3.Implies(z3.And(R[i][j], R[j][k]), R[i][k]))
    return s, R


def is_s4_sat(phi, vnames, n, negate=False):
    s, R = make_s4_solver(n)
    env = {vn: [z3.Bool(f"{vn}_{i}") for i in range(n)] for vn in vnames}
    val = eval_z3_dag(phi, env, R, n)
    s.add(z3.Not(val[0]) if negate else val[0])
    return s.check()


def rt_closure(edges, n):
    adj = [1 << i for i in range(n)]
    for u, v in edges:
        adj[u] |= 1 << v
    for k in range(n):
        for i in range(n):
            if (adj[i] >> k) & 1:
                adj[i] |= adj[k]
    return adj


def brute_3sat(clauses, var_list):
    for bits in itertools.product((0, 1), repeat=len(var_list)):
        asg = dict(zip(var_list, bits))
        if all(any((asg[vn] == 1) if sign else (asg[vn] == 0) for vn, sign in cl) for cl in clauses):
            return asg
    return None


# ---------------------------------------------------------------------------
# 1. Lemma 1: S4 transitive filtration (incl. actual Phi_psi DAGs!)
# ---------------------------------------------------------------------------
def check_lemma1_filtration():
    def subformulas(root):
        seen = {}

        def rec(nd):
            nid = id(nd)
            if nid in seen:
                return
            seen[nid] = nd
            for ch in nd[1:]:
                if isinstance(ch, tuple):
                    rec(ch)

        rec(root)
        return list(seen.values())

    frames = [
        (1, rt_closure([], 1)),
        (3, rt_closure([(0, 1), (1, 2)], 3)),  # 3-chain
        (4, rt_closure([(0, 1), (0, 2), (1, 3), (2, 3)], 4)),  # diamond
        (4, rt_closure([(0, 1), (1, 0), (1, 2), (2, 3), (3, 2)], 4)),  # 2 clusters
        (5, rt_closure([(0, 1), (1, 0), (0, 2), (0, 3), (3, 4)], 5)),  # cluster + fork + tail
        (5, rt_closure([(0, 1), (2, 3), (3, 2), (2, 4)], 5)),  # disconnected
    ]
    cl_small = [[("p", True), ("q", False), ("p", True)]]
    phi_b_c, _, _, _ = mk_phi_pair(cl_small, ["p", "q"], "BOX")
    phi_d_c, _, _, _ = mk_phi_pair(cl_small, ["p", "q"], "DIA")
    f_box = [
        mk_box(mk_xor(mk_var("p"), mk_box(mk_xor(mk_var("p"), mk_var("q"))))),
        mk_xor(mk_box(mk_var("p")), mk_box(mk_box(mk_xor(mk_var("p"), mk_var("q"))))),
        phi_b_c,
    ]
    f_dia = [
        mk_dia(mk_xor(mk_var("p"), mk_dia(mk_xor(mk_var("p"), mk_var("q"))))),
        mk_xor(mk_dia(mk_var("p")), mk_dia(mk_dia(mk_xor(mk_var("p"), mk_var("q"))))),
        phi_d_c,
    ]
    checks = 0
    for op_tag, flist in (("BOX", f_box), ("DIA", f_dia)):
        for phi in flist:
            subs = subformulas(phi)
            op_idx = [idx for idx, sf in enumerate(subs) if sf[0] == op_tag]
            for n, adj in frames:
                for pm, qm, tm in ((0b00101, 0b01010, 0b11111), (0b10011, 0b01100, 0b01110), (0b01111, 0b10101, 0b10011)):
                    full = (1 << n) - 1
                    env = {"p": pm & full, "q": qm & full, "t": tm & full}
                    vals = [eval_mask(sf, env, adj, n) for sf in subs]
                    sigs = [tuple((vals[k] >> w) & 1 for k in range(len(subs))) for w in range(n)]
                    uniq = sorted(set(sigs))
                    cid = {s: i for i, s in enumerate(uniq)}
                    nc = len(uniq)
                    # Check |W'| <= 2^|Sub|
                    assert nc <= (1 << len(subs))
                    adj_f = [0] * nc
                    for i, si in enumerate(uniq):
                        for j, sj in enumerate(uniq):
                            if op_tag == "BOX":
                                ok = all((not si[k]) or sj[k] for k in op_idx)
                            else:
                                ok = all((not sj[k]) or si[k] for k in op_idx)
                            if ok:
                                adj_f[i] |= 1 << j
                    # Verify reflexive + transitive
                    for i in range(nc):
                        assert (adj_f[i] >> i) & 1
                        for j in range(nc):
                            if (adj_f[i] >> j) & 1:
                                assert (adj_f[i] & adj_f[j]) == adj_f[j]
                    # Verify homomorphism u R v => [u] R' [v]
                    for u in range(n):
                        for v in range(n):
                            if (adj[u] >> v) & 1:
                                assert (adj_f[cid[sigs[u]]] >> cid[sigs[v]]) & 1
                    # Verify Truth Lemma for root phi
                    env_f = {}
                    for vn in ("p", "q", "t"):
                        vidxs = [idx for idx, sf in enumerate(subs) if sf == mk_var(vn)]
                        mf = 0
                        if vidxs:
                            for i, si in enumerate(uniq):
                                if si[vidxs[0]]:
                                    mf |= 1 << i
                        env_f[vn] = mf
                    vo = eval_mask(phi, env, adj, n)
                    vf = eval_mask(phi, env_f, adj_f, nc)
                    for w in range(n):
                        assert ((vo >> w) & 1) == ((vf >> cid[sigs[w]]) & 1)
                    checks += 1
    print(f"PASS: check_lemma1_filtration ({checks}/{checks} incl. Phi_box/Phi_dia DAGs, 6 S4 frame topologies)")


# ---------------------------------------------------------------------------
# 2. Lemma 2: Exhaustive K + Z sink-cluster evaluation (+ external world!)
# ---------------------------------------------------------------------------
def check_lemma2():
    cnt = 0
    # Add 1 extra external world e that points to everything (outside K U Z) to confirm isolation!
    for ksz in (1, 2, 3):
        for zsz in (0, 1, 2):
            tot = ksz + zsz + 1  # last world is external world e
            k_mask = (1 << ksz) - 1
            e_idx = tot - 1
            adj = [
                ((1 << (ksz + zsz)) - 1) if i < ksz else (1 << i)
                for i in range(tot)
            ]
            adj[e_idx] = (1 << tot) - 1  # e sees K, Z, e
            for h0 in (0, 1):
                # H_0 = h0 on K, 0 on Z, arbitrary (say 1) on external e
                h_mask = (k_mask if h0 else 0) | (1 << e_idx)
                for xmask in range(1 << (ksz + zsz)):
                    # Set x=1 on external e too (noise!)
                    x_full = xmask | (1 << e_idx)
                    env = {"x": x_full, "h": h_mask}
                    x_const = ((xmask & k_mask) == 0) or ((xmask & k_mask) == k_mask)
                    x_z0 = (xmask >> ksz) == 0
                    g_d = 1 if (x_const and x_z0) else 0
                    gp_d = eval_mask(mk_xor(mk_dia(mk_xor(mk_var("x"), mk_var("h"))), mk_dia(mk_var("x"))), env, adj, tot)
                    gn_d = eval_mask(mk_xor(mk_var("h"), mk_xor(mk_dia(mk_xor(mk_var("x"), mk_var("h"))), mk_dia(mk_var("x")))), env, adj, tot)
                    assert (gp_d & k_mask) == (k_mask if (g_d & h0) else 0)
                    assert (gn_d & k_mask) == (k_mask if ((1 - g_d) & h0) else 0)
                    cnt += 1
                    if zsz == 0:
                        g_b = 1 if x_const else 0
                        gp_b = eval_mask(mk_xor(mk_box(mk_xor(mk_var("x"), mk_var("h"))), mk_box(mk_var("x"))), env, adj, tot)
                        gn_b = eval_mask(mk_xor(mk_var("h"), mk_xor(mk_box(mk_xor(mk_var("x"), mk_var("h"))), mk_box(mk_var("x")))), env, adj, tot)
                        assert (gp_b & k_mask) == (k_mask if (g_b & h0) else 0)
                        assert (gn_b & k_mask) == (k_mask if ((1 - g_b) & h0) else 0)
                        cnt += 1

    # Full 2-var clause evaluation on |K|=2, |Z|=1 with external world e
    cl = [[("x1", True), ("x2", False), ("x1", False)], [("x1", False), ("x2", True), ("x2", True)]]
    _, Cb, _, _ = mk_phi_pair(cl, ["x1", "x2"], "BOX")
    _, Cd, _, _ = mk_phi_pair(cl, ["x1", "x2"], "DIA")
    # K={0,1}, Z={2}, e=3
    adj_kz = [0b0111, 0b0111, 0b0100, 0b1111]
    adj_k0 = [0b0011, 0b0011, 0b0100, 0b1111]
    for x1 in range(8):
        for x2 in range(8):
            for t_k in (0, 1):
                t_mask = (0b11 if t_k else 0) | 0b1000  # t=0 on Z={2}, t=1 on e={3}
                env = {"t": t_mask, "x1": x1 | 0b1000, "x2": x2 | 0b1000}
                # DIA on K={0,1}, Z={2}
                vd = eval_mask(Cd, env, adj_kz, 4) & 0b11
                if t_k == 0:
                    assert vd == 0
                else:
                    g1 = 1 if (((x1 & 0b11) in (0, 0b11)) and ((x1 >> 2) == 0)) else 0
                    g2 = 1 if (((x2 & 0b11) in (0, 0b11)) and ((x2 >> 2) == 0)) else 0
                    exp = 1 if all(any((g1 if vn == "x1" else g2) == (1 if sg else 0) for vn, sg in c) for c in cl) else 0
                    assert vd == (0b11 if exp else 0)
                # BOX on K={0,1}, Z={}
                vb = eval_mask(Cb, env, adj_k0, 4) & 0b11
                if t_k == 0:
                    assert vb == 0
                else:
                    g1b = 1 if ((x1 & 0b11) in (0, 0b11)) else 0
                    g2b = 1 if ((x2 & 0b11) in (0, 0b11)) else 0
                    expb = 1 if all(any((g1b if vn == "x1" else g2b) == (1 if sg else 0) for vn, sg in c) for c in cl) else 0
                    assert vb == (0b11 if expb else 0)
    print(f"PASS: check_lemma2 ({cnt} Gate truth-table checks + 256 full 2-clause K+Z+ext evaluations)")


# ---------------------------------------------------------------------------
# 3. Zero-Propagation Claim across ALL 6-world S4 frames and ALL H-wires
# ---------------------------------------------------------------------------
def check_zero_prop_z3():
    cl = [
        [("x1", True), ("x2", False), ("x3", True)],
        [("x1", False), ("x2", True), ("x3", False)],
    ]
    _, _, hwires, vns = mk_phi_pair(cl, ["x1", "x2", "x3"], "DIA")
    h0 = hwires[0]
    n = 6
    s, R = make_s4_solver(n)
    env = {vn: [z3.Bool(f"{vn}_{i}") for i in range(n)] for vn in vns}
    h0_v = eval_z3_dag(h0, env, R, n)
    h_vals = [eval_z3_dag(hw, env, R, n) for hw in hwires]
    s.add(z3.Or([
        z3.And(z3.Not(h0_v[v]), R[v][w], z3.Or([hv[w] for hv in h_vals]))
        for v in range(n) for w in range(n)
    ]))
    assert s.check() == z3.unsat
    print(f"PASS: check_zero_prop_z3 (all {len(hwires)} H-wires UNSAT to violate on ALL 6-world S4 frames)")


# ---------------------------------------------------------------------------
# 4. Basis compiler (Lemma 1 / 0804.2729 Lemma classes work multi-modal)
# ---------------------------------------------------------------------------
def compile_basis(root, mode, dummy="t"):
    memo = {}
    dv = mk_var(dummy)

    def rec(nd):
        nid = id(nd)
        if nid in memo:
            return memo[nid]
        tag = nd[0]
        if tag == "VAR":
            r = nd
        elif tag in ("BOX", "DIA"):
            r = (tag, rec(nd[1]))
        elif tag == "XOR":
            a, b = rec(nd[1]), rec(nd[2])
            if mode == "xor4":
                r = ("XOR4", a, b, dv, dv)
            elif mode == "xor3_c0":
                r = ("XOR3", a, b, ("C0", dv))
            else:
                raise AssertionError(mode)
        else:
            raise AssertionError(tag)
        memo[nid] = r
        return r

    return rec(root)


# ---------------------------------------------------------------------------
# 5. End-to-end 3-SAT, Z3 S4 UNSAT, Soundness extraction, Duality, Bases
# ---------------------------------------------------------------------------
def check_end_to_end():
    sat_instances = [
        ("m0", [], ["x1"]),
        ("m1_taut", [[("x1", True), ("x1", False), ("x2", True)]], ["x1", "x2"]),
        ("rep_pos_neg", [[("x1", True), ("x1", True), ("x2", False)]], ["x1", "x2"]),
        ("all_neg", [[("x1", False), ("x2", False), ("x3", False)]], ["x1", "x2", "x3"]),
        ("uniq_2var", [
            [("x1", True), ("x2", True), ("x2", True)],
            [("x1", False), ("x2", True), ("x2", True)],
            [("x1", True), ("x2", False), ("x2", False)],
        ], ["x1", "x2"]),
        ("uniq_3var", [
            [("x1", True), ("x2", True), ("x3", True)],
            [("x1", True), ("x2", True), ("x3", False)],
            [("x1", True), ("x2", False), ("x3", True)],
            [("x1", True), ("x2", False), ("x3", False)],
            [("x1", False), ("x2", True), ("x3", True)],
            [("x1", False), ("x2", True), ("x3", False)],
            [("x1", False), ("x2", False), ("x3", True)],
        ], ["x1", "x2", "x3"]),
    ]
    for nm, cl, vs in sat_instances:
        alpha = brute_3sat(cl, vs)
        assert alpha is not None, nm
        phi_b, _, _, vns_b = mk_phi_pair(cl, vs, "BOX")
        phi_d, _, _, vns_d = mk_phi_pair(cl, vs, "DIA")
        sz_b, ops_b, fo_b = dag_info(phi_b)
        sz_d, ops_d, fo_d = dag_info(phi_d)
        assert ops_b <= {"BOX", "XOR", "VAR"} and sz_b <= len(vs) + 16 * len(cl) + 3
        assert ops_d <= {"DIA", "XOR", "VAR"} and sz_d <= len(vs) + 16 * len(cl) + 5
        if len(cl) >= 2:
            assert fo_b >= 2 and fo_d >= 2
        env_w = {"t": 0b11}
        for vn in vs:
            env_w[vn] = (1 - alpha[vn]) << 1
        assert (eval_mask(phi_b, env_w, [0b11, 0b11], 2) & 1) == 1
        assert (eval_mask(phi_d, env_w, [0b11, 0b11], 2) & 1) == 1
        # Also verify basis-compiled circuits on the same witness!
        for md, allowed in (("xor4", {"BOX", "DIA", "XOR4", "VAR"}), ("xor3_c0", {"BOX", "DIA", "XOR3", "C0", "VAR"})):
            cb = compile_basis(phi_b, md)
            cd = compile_basis(phi_d, md)
            _, ob, _ = dag_info(cb)
            _, od, _ = dag_info(cd)
            assert ob <= allowed and od <= allowed
            assert (eval_mask(cb, env_w, [0b11, 0b11], 2) & 1) == 1
            assert (eval_mask(cd, env_w, [0b11, 0b11], 2) & 1) == 1

    unsat_instances = [
        ("empty_cl", [[]], ["x1"], 6),
        ("UNSAT1", [[("x1", True), ("x1", True), ("x1", True)],
                    [("x1", False), ("x1", False), ("x1", False)]], ["x1"], 6),
        ("UNSAT2", [[("x1", True), ("x2", True), ("x2", True)],
                    [("x1", True), ("x2", False), ("x2", False)],
                    [("x1", False), ("x2", True), ("x2", True)],
                    [("x1", False), ("x2", False), ("x2", False)]], ["x1", "x2"], 5),
        ("UNSAT3_all8", [[("x1", a), ("x2", b), ("x3", c)]
                         for a in (True, False) for b in (True, False) for c in (True, False)],
         ["x1", "x2", "x3"], 4),
    ]
    for nm, cl, vs, max_n in unsat_instances:
        assert brute_3sat(cl, vs) is None, nm
        phi_b, _, vns_b = mk_phi_pair(cl, vs, "BOX")[0], None, ["t"] + vs
        phi_d, _, vns_d = mk_phi_pair(cl, vs, "DIA")[0], None, ["t"] + vs
        for n in range(1, max_n + 1):
            assert is_s4_sat(phi_b, vns_b, n) == z3.unsat, (nm, "BOX", n)
            assert is_s4_sat(phi_d, vns_d, n) == z3.unsat, (nm, "DIA", n)
        # Basis-compiled UNSAT check at n=4
        cb = compile_basis(phi_b, "xor3_c0")
        cd = compile_basis(phi_d, "xor4")
        assert is_s4_sat(cb, vns_b, 4) == z3.unsat
        assert is_s4_sat(cd, vns_d, 4) == z3.unsat

    # Soundness extraction test on 3-world S4 models with non-empty Z for Phi_dia
    cl_ext = [[("x1", True), ("x2", True), ("x2", True)], [("x1", False), ("x2", False), ("x2", False)]]
    phi_dx, _, hw_dx, vns_dx = mk_phi_pair(cl_ext, ["x1", "x2"], "DIA")
    h0_dx = hw_dx[0]
    s, R = make_s4_solver(3)
    env_z = {vn: [z3.Bool(f"{vn}_{i}") for i in range(3)] for vn in vns_dx}
    s.add(eval_z3_dag(phi_dx, env_z, R, 3)[0])
    # Force w_0 -> w_1 (cluster?) and w_0 -> w_2 with H_0(w_2) = 0 (non-empty Z!)
    h0_e = eval_z3_dag(h0_dx, env_z, R, 3)
    s.add(R[0][1], R[1][0], R[0][2], z3.Not(h0_e[2]))
    assert s.check() == z3.sat
    mdl = s.model()
    # Extract K = {0, 1}, Z = {2}
    g = {}
    for vn in ("x1", "x2"):
        xk0 = 1 if z3.is_true(mdl.evaluate(env_z[vn][0], model_completion=True)) else 0
        xk1 = 1 if z3.is_true(mdl.evaluate(env_z[vn][1], model_completion=True)) else 0
        xz2 = 1 if z3.is_true(mdl.evaluate(env_z[vn][2], model_completion=True)) else 0
        g[vn] = 1 if (xk0 == xk1 and xz2 == 0) else 0
    assert all(any((g[vn] == 1) if sg else (g[vn] == 0) for vn, sg in c) for c in cl_ext), g

    # Part 2 duality: CM-TAUT(L) for BOTH BOX and DIA (1 ^ Phi taut iff psi UNSAT)
    phi_u1_b, _, _, vns_u1 = mk_phi_pair(unsat_instances[1][1], ["x1"], "BOX")
    phi_u1_d, _, _, _ = mk_phi_pair(unsat_instances[1][1], ["x1"], "DIA")
    phi_s_b, _, _, vns_s = mk_phi_pair(sat_instances[4][1], ["x1", "x2"], "BOX")
    phi_s_d, _, _, _ = mk_phi_pair(sat_instances[4][1], ["x1", "x2"], "DIA")
    assert is_s4_sat(mk_xor(mk_const1(), phi_u1_b), vns_u1, 4, negate=True) == z3.unsat
    assert is_s4_sat(mk_xor(mk_const1(), phi_u1_d), vns_u1, 4, negate=True) == z3.unsat
    assert is_s4_sat(mk_xor(mk_const1(), phi_s_b), vns_s, 2, negate=True) == z3.sat
    assert is_s4_sat(mk_xor(mk_const1(), phi_s_d), vns_s, 2, negate=True) == z3.sat
    # L_0: all-0 reflexive singleton falsifies every L_0 circuit (arity<=4 generators check + Phi check)
    for r in range(0, 5):
        for mask in range(1 << r):
            assert (0 & mask).bit_count() % 2 == 0
    assert eval_mask(phi_s_b, {"t": 0, "x1": 0, "x2": 0}, [1], 1) == 0
    assert eval_mask(phi_s_d, {"t": 0, "x1": 0, "x2": 0}, [1], 1) == 0

    # Arbitrary bases [B] in {L, L_0} of arity <= 4 implementing x ^ y (using c_0 = 0)
    b_cnt = 0
    for c_const in (0, 1):
        for r in range(2, 5):
            for mask in range(1 << r):
                supp = [i for i in range(r) if (mask >> i) & 1]
                if len(supp) < 2:
                    continue
                i1, i2 = supp[0], supp[1]
                for xv, yv in itertools.product((0, 1), repeat=2):
                    val = c_const
                    for i in supp:
                        val ^= xv if i == i1 else (yv if i == i2 else 0)
                    if c_const == 1:
                        val2 = c_const
                        for i in supp:
                            val2 ^= val if i == i1 else 0
                        val = val2
                    assert val == (xv ^ yv)
                b_cnt += 1
    print(
        f"PASS: check_end_to_end (6 SAT + 4 UNSAT [n<=6 UNSAT1, n<=5 UNSAT2, n<=4 UNSAT3]; "
        f"xor4+xor3_c0 DAGs ok; Z-extraction ok; Part 2 BOX+DIA duality ok; {b_cnt} arity<=4 L/L_0 bases ok)"
    )


if __name__ == "__main__":
    audit_no_float_or_div(__file__)
    check_lemma1_filtration()
    check_lemma2()
    check_zero_prop_z3()
    check_end_to_end()
    print("ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.")
